orders_db = {
    "ORD123": {"status": "delayed", "amount": 499, "days_delayed": 10},
    "ORD456": {"status": "shipped", "amount": 299, "days_delayed": 2},
    "ORD789": {"status": "lost", "amount": 799, "days_delayed": 15}
}

customers_db = {
    "user1@test.com": {"tier": "gold"},
    "user2@test.com": {"tier": "silver"}
}

orders_db = {
    "ORD123": {"status": "delayed", "amount": 499, "days_delayed": 10},  # refund
    "ORD456": {"status": "shipped", "amount": 299, "days_delayed": 2},   # NOT eligible
    "ORD789": {"status": "lost", "amount": 799, "days_delayed": 15}      # refund
}