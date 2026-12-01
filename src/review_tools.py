import json
from pathlib import Path

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Ticket output file
TICKETS_FILE = BASE_DIR / "outputs" / "tickets.json"


def create_review_ticket(claim, policy, reason):

    ticket = {
        "claim_id": claim["claim_id"],
        "policy_id": policy["policy_id"],
        "customer_name": policy["customer_name"],
        "amount_claimed": claim["amount_claimed"],
        "reason": reason,
        "status": "OPEN"
    }

    # Load existing tickets
    if TICKETS_FILE.exists():
        with open(TICKETS_FILE, "r") as file:
            tickets = json.load(file)
    else:
        tickets = []
    # Prevent duplicate tickets
    existing_claim_ids = [
        item["claim_id"] for item in tickets
    ]
    
    if claim["claim_id"] not in existing_claim_ids:
        tickets.append(ticket)
    # Save tickets
    with open(TICKETS_FILE, "w") as file:
        json.dump(tickets, file, indent=4)

    return ticket

# Test the review-ticket tool
if __name__ == "__main__":

    sample_claim = {
        "claim_id": "CLM5001",
        "amount_claimed": 340000
    }

    sample_policy = {
        "policy_id": "POL1025",
        "customer_name": "Rohan Gowda"
    }

    ticket = create_review_ticket(
        sample_claim,
        sample_policy,
        "High claim amount requires manual review"
    )

    print("Review ticket created successfully!")
    print(ticket)