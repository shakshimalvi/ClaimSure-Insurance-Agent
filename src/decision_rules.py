# Apply insurance claim decision rules

def apply_rules(claim, policy):

    # Rule 1: Check policy status
    if policy["status"] != "Active":
        return "REJECT"

    # Rule 2: Check required documents
    if claim["documents_attached"] == "N":
        return "REQUEST_DOCUMENTS"

    # Rule 3: Check high-risk conditions
    if (
        claim["amount_claimed"] > 200000
        or policy["claims_last_12m"] >= 4
        or policy["policy_age_days"] < 30
    ):
        return "ESCALATE_MANUAL_REVIEW"

    # Rule 4: Approve the claim
    return "APPROVE"
# Test the decision rules
if __name__ == "__main__":
    from data_tools import get_claim, get_policy

    claim = get_claim("CLM5001")
    policy = get_policy(claim["policy_id"])

    decision = apply_rules(claim, policy)

    print("\nCLAIM ID:", claim["claim_id"])
    print("DECISION:", decision)