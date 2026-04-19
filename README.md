#  AutoSupport AI – Autonomous Support Resolution Agent 

## Problem Statement

ShopWave receives a large number of repetitive support tickets daily.
Most are handled manually, causing delays and inefficiency.

This project builds an **Autonomous AI Agent** that:

* Understands support tickets
* Makes decisions
* Takes real actions (refund / escalate)
* Logs every step for auditability

---

## Key Features

### Multi-step Reasoning

The agent does not stop at classification — it performs:

* Customer lookup
* Order validation
* Refund eligibility check
* Final action (refund / escalate)

---

### 🔹 Tool Chaining (Agentic Behavior)

Each ticket triggers a chain of tools:
get_customer → get_order → check_refund → issue_refund → send_reply

---

### Concurrency

Tickets are processed **in parallel using asyncio**, improving efficiency.

---

### Failure Handling

* Retry on tool failure
* Escalation on low confidence
* Graceful handling of invalid data

---

### Audit Logging

Every decision is logged:

* Tool calls
* Classification
* Final action

No black-box outputs — fully explainable AI.

---

##  Tech Stack

* Python
* Streamlit (UI)
* Asyncio (Concurrency)
* JSON (Data handling)

---

## ▶How to Run

```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

---

##  Architecture

The system follows an agentic pipeline:

User → Dashboard → Agent → Tool Chain → Decision → Audit Logs

(See architecture diagram below)

---

##  Failure Modes

1. Tool Timeout → Retry → Escalation
2. Invalid Data → Validation → Stop action
3. Low Confidence → Escalate to human

---

##  Demo

https://drive.google.com/file/d/1x0Uumsh7fpy2SFiECo6lBKlwA0uPaDeD/view?usp=drive_link

---

##  Why This is Different

This is NOT a chatbot.

It is a **true autonomous agent** that:

* Takes real actions
* Uses tools intelligently
* Handles uncertainty
* Explains every decision

---

##  Conclusion

This system demonstrates how AI agents can replace repetitive support workflows with:

* Speed
* Accuracy
* Transparency

---
