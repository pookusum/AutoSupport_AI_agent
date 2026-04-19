import asyncio
from tools import *
from classifier import classify_ticket
from logger import log_action

async def handle_ticket(ticket):
    log = {"ticket_id": ticket["id"], "steps": []}

    try:
        classification = classify_ticket(ticket)
        log["classification"] = classification

        # Confidence check
        if classification["confidence"] < 0.7:
            result = await escalate(
                ticket["id"],
                "Low confidence classification",
                "medium"
            )
            log["final"] = result
            log_action(log)
            return result

        # TOOL CHAIN (minimum 3 calls)
        customer = await get_customer(ticket["email"])
        log["steps"].append("get_customer")

        order = await get_order(ticket["order_id"])
        log["steps"].append("get_order")

        try:
            eligibility = await check_refund_eligibility(ticket["order_id"])
            log["steps"].append("check_refund")

        except Exception as e:
            # Retry once
            try:
                eligibility = await check_refund_eligibility(ticket["order_id"])
            except:
                result = await escalate(
                    ticket["id"],
                    "Refund check failed twice",
                    "high"
                )
                log["final"] = result
                log_action(log)
                return result

        if eligibility["eligible"]:
            refund = await issue_refund(
                ticket["order_id"],
                order["amount"]
            )
            log["steps"].append("issue_refund")

            reply = await send_reply(
                ticket["id"],
                f"Refund of ₹{order['amount']} initiated."
            )
            log["steps"].append("send_reply")

            log["final"] = reply
            log_action(log)
            return reply

        else:
            result = await escalate(
                ticket["id"],
                "Not eligible for refund",
                "low"
            )
            log["final"] = result
            log_action(log)
            return result

    except Exception as e:
        result = await escalate(
            ticket["id"],
            str(e),
            "high"
        )
        log["error"] = str(e)
        log["final"] = result
        log_action(log)
        return result