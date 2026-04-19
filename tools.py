import random
import asyncio

async def get_customer(email):
    await asyncio.sleep(0.5)
    return {"email": email, "tier": "gold", "history": "frequent buyer"}

async def get_order(order_id):
    await asyncio.sleep(0.5)
    return {"order_id": order_id, "status": "delayed", "amount": 499}

async def check_refund_eligibility(order_id):
    await asyncio.sleep(0.5)

    # simulate failure sometimes
    if random.random() < 0.2:
        raise Exception("Timeout in refund eligibility")

    return {"eligible": True, "reason": "delay > 7 days"}

async def issue_refund(order_id, amount):
    await asyncio.sleep(0.5)
    return {"status": "success", "refund": amount}

async def send_reply(ticket_id, message):
    await asyncio.sleep(0.2)
    return {"ticket_id": ticket_id, "message": message}

async def escalate(ticket_id, summary, priority):
    return {
        "ticket_id": ticket_id,
        "summary": summary,
        "priority": priority,
        "status": "escalated"
    }
    
from mock_db import orders_db, customers_db

async def get_order(order_id):
    await asyncio.sleep(0.5)

    if order_id not in orders_db:
        raise Exception("Order not found")

    return orders_db[order_id]