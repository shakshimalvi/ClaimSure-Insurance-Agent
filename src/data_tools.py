
import pandas as pd
from pathlib import Path

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define CSV file paths
CLAIMS_FILE = BASE_DIR / "data" / "claims.csv"
POLICIES_FILE = BASE_DIR / "data" / "policies.csv"

# Load datasets
claims_df = pd.read_csv(CLAIMS_FILE)
policies_df = pd.read_csv(POLICIES_FILE)

print("Datasets loaded successfully!")
print("Total claims:", len(claims_df))
print("Total policies:", len(policies_df))


# Tool 1: Get claim details
def get_claim(claim_id):

    claim = claims_df[
        claims_df["claim_id"] == claim_id
    ]

    if claim.empty:
        raise ValueError(f"Claim ID {claim_id} not found!")

    return claim.iloc[0].to_dict()


# Tool 2: Get policy details
def get_policy(policy_id):

    policy = policies_df[
        policies_df["policy_id"] == policy_id
    ]

    if policy.empty:
        raise ValueError(f"Policy ID {policy_id} not found!")

    return policy.iloc[0].to_dict()


# Test both tools
if __name__ == "__main__":

    first_claim_id = claims_df.iloc[0]["claim_id"]

    claim = get_claim(first_claim_id)

    print("\nCLAIM DETAILS:")
    print(claim)

    policy_id = claim["policy_id"]

    policy = get_policy(policy_id)

    print("\nPOLICY DETAILS:")
    print(policy)
