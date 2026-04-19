import asyncio
import json
from agent import handle_ticket

async def main():
    with open("tickets.json") as f:
        tickets = json.load(f)

    tasks = [handle_ticket(ticket) for ticket in tickets]

    results = await asyncio.gather(*tasks)

    print("\nFinal Results:\n")
    for r in results:
        print(r)

if __name__ == "__main__":
    asyncio.run(main())