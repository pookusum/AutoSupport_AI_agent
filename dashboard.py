import streamlit as st
import asyncio
import json
from agent import handle_ticket


import os
import time

st.title("AutoSupport AI - Live Agent 🤖 Dashboard")
st.caption("Autonomous agent resolving tickets using multi-step reasoning, tool chaining, and failure handling")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ticket_path = os.path.join(BASE_DIR, "tickets.json")

with open(ticket_path) as f:
    tickets = json.load(f)

st.subheader("Incoming Tickets")

for t in tickets:
    st.write(f"Ticket {t['id']}: {t['text']}")


async def run_all(tickets):
    tasks = [handle_ticket(t) for t in tickets]
    return await asyncio.gather(*tasks)

unique_tickets = []
seen_ids = set()

for t in tickets:
    if t['id'] not in seen_ids:
        unique_tickets.append(t)
        seen_ids.add(t['id'])

tickets = unique_tickets


if st.button("Process Tickets"):

    st.info("Processing tickets in parallel...")

    start = time.time()

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    results = loop.run_until_complete(run_all(tickets))

    end = time.time()
    time_taken = round(end - start, 2)

    st.write(f"Processed in {time_taken} seconds")

   
    st.subheader(" Results")

    #for r in results:
        #st.success(r)
    seen = set()
    for r in results:
        if str(r) not in seen:
            st.success(r)
            seen.add(str(r))




    log_path = os.path.join(BASE_DIR, "audit_log.json")

    with open(log_path) as f:
        logs = json.load(f)



    st.subheader(" Audit Summary")

    for log in logs:
        st.markdown(f"Ticket {log['ticket_id']}")

        st.write(f"**Category:** {log['classification']['category']}")
        st.write(f"**Priority:** {log['classification']['priority']}")
        st.write(f"**Confidence:** {log['classification']['confidence']}")

        st.write(f"**Steps Taken:** {' → '.join(log['steps'])}")



        final_str = str(log['final']).lower()

        if "refund" in final_str:
            st.success("Refund Successfully Initiated")
            st.write(" Reasoning: Order delay > threshold → eligible for refund")

        elif "escalated" in final_str:
            st.error("Escalated to human")
            st.write(" Reasoning: Low confidence / failure in processing")
            st.json(log['final'])

        else:
            st.warning("Not eligible")
            st.write("Reasoning: Order does not meet refund criteria")



        if "retry" in str(log).lower():
            st.warning("Tool failure handled with retry")

        with st.expander(f"Details for Ticket {log['ticket_id']}"):
            st.json(log)

        st.markdown("---")


    
    st.metric("Tickets Processed", len(results))

    st.progress(log['classification']['confidence'])
    