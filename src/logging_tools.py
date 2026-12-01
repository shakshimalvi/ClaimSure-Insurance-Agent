
from datetime import datetime
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "decisions.json"


def log_decision(claim, decision, payout):

    # Create logs folder if it does not exist
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "claim_id": claim["claim_id"],
        "policy_id": claim["policy_id"],
        "decision": decision,
        "payout": payout
    }

    # Load existing logs
    if LOG_FILE.exists():
        with open(LOG_FILE, "r") as file:
            logs = json.load(file)
    else:
        logs = []

    # Prevent duplicate decision logs
    existing_claim_ids = [
        item["claim_id"] for item in logs
    ]

    if claim["claim_id"] not in existing_claim_ids:
        logs.append(log_entry)

    # Save logs
    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)

    return log_entry


if __name__ == "__main__":

    sample_claim = {
        "claim_id": "CLM5001",
        "policy_id": "POL1025"
    }

    log_entry = log_decision(
        sample_claim,
        "REQUEST_DOCUMENTS",
        0
    )

    print("Decision logged successfully!")
    print(log_entry)
