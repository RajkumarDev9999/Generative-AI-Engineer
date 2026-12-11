# Day 3 - 5 Tickets Cleaning

tickets = [
    {"title": " VPN keeps dropping ", "description": " VPN disconnect avthundi "},
    {"title": "   ", "description": "Password marchali"},
    {"title": "Invoice copy", "description": ""},
    {"title": "  Laptop slow ", "description": " Boot avvatledhu "},
    {"title": "Wifi issue", "description": "Wifi connect avvatledhu"},
]

for ticket in tickets:
    try:
        title = ticket["title"].strip()
        desc = ticket["description"].strip()

        if title == "" or desc == "":
            print(f"NEEDS REVIEW: {ticket}")
        else:
            print(f"OK: {title} | {desc}")

    except Exception as e:
        print(f"ERROR: {e} - Ticket: {ticket}")

print("Day 3 Done!")