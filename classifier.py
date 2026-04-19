def classify_ticket(ticket):
    text = ticket["text"].lower()

    if "refund" in text or "not delivered" in text:
        return {
            "category": "refund",
            "priority": "high",
            "confidence": 0.9
        }

    elif "login" in text:
        return {
            "category": "login",
            "priority": "medium",
            "confidence": 0.85
        }

    return {
        "category": "general",
        "priority": "low",
        "confidence": 0.6
    }