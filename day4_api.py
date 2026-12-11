# Day 4 - API ante enti? Request -> Response

import json

api_response = '''
{
    "status": "success",
    "tickets": [
        {"title": " VPN keeps dropping ", "description": " VPN disconnect avthundi "},
        {"title": "   ", "description": "Password marchali"},
        {"title": "Invoice copy", "description": ""}
    ]
}
'''

data = json.loads(api_response)

print(f"API Status: {data['status']}")
print("--- Tickets ---")

for ticket in data["tickets"]:
    try:
        title = ticket["title"].strip()
        desc = ticket["description"].strip()

        if title == "" or desc == "":
            print(f"NEEDS REVIEW: {ticket}")
        else:
            print(f"OK: {title} | {desc}")

    except Exception as e:
        print(f"ERROR: API lo problem - {e}")

print("Day 4 Done!")