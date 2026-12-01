# Calculate insurance claim payout

def calculate_payout(claim, policy):

    amount_claimed = claim["amount_claimed"]
    deductible = policy["deductible"]
    coverage_limit = policy["coverage_limit"]

    payout = max(
        0,
        min(amount_claimed - deductible, coverage_limit)
    )

    return payout

# Test the payout calculator
if __name__ == "__main__":

    sample_claim = {
        "amount_claimed": 80000
    }

    sample_policy = {
        "deductible": 5000,
        "coverage_limit": 100000
    }

    payout = calculate_payout(sample_claim, sample_policy)

    print("Calculated Payout: ₹", payout)