                ┌────────────────────┐
                │   User Dashboard   │
                └─────────┬──────────┘
                          ↓
                ┌────────────────────┐
                │   Agent Controller │
                │   (Async Engine)   │
                └─────────┬──────────┘
                          ↓
                ┌────────────────────┐
                │  Classification     │
                │ (category, priority)│
                └─────────┬──────────┘
                          ↓
        ┌───────────────────────────────────┐
        │        Tool Chain Execution       │
        │                                   │
        │  get_customer()                   │
        │  get_order()                      │
        │  check_refund()                  │
        │  issue_refund()                  │
        │  send_reply()                    │
        └─────────┬───────────────────────┘
                          ↓
        ┌───────────────────────────────────┐
        │ Decision Engine                   │
        │ - Refund                          │
        │ - Not Eligible                    │
        │ - Escalate                        │
        └─────────┬───────────────────────┘
                          ↓
        ┌───────────────────────────────────┐
        │ Audit Logger                      │
        │ - Steps                           │
        │ - Reasoning                       │
        │ - Final Output                    │
        └───────────────────────────────────┘