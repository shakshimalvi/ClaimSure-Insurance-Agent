import pandas as pd
from pathlib import Path
from data_tools import BASE_DIR, get_claim, get_policy
from decision_rules import apply_rules
from payout import calculate_payout
from review_tools import create_review_ticket
from logging_tools import log_decision
from llm_tools import explain_claim_decision
import time


def process_claim(claim_id):

    # Step 1: Get claim details
    claim = get_claim(claim_id)

    # Step 2: Get policy details
    policy = get_policy(claim["policy_id"])

    # Step 3: Apply decision rules
    decision = apply_rules(claim, policy)

    # Step 4: Calculate payout
    if decision == "APPROVE":
        payout = calculate_payout(claim, policy)
    else:
        payout = 0

    # Step 5: Create review ticket if needed
    if decision == "ESCALATE_MANUAL_REVIEW":
        create_review_ticket(
            claim,
            policy,
            "Claim requires manual review"
        )

    # Step 6: Generate AI explanation
    explanation = explain_claim_decision(
        claim,
        policy,
        decision,
        payout
    )

    # Step : Log final decision
    log_decision(claim, decision, payout)

    return {
        "claim_id": claim_id,
        "decision": decision,
        "payout": payout,
        "explanation": explanation
    }


# Test the main agent
if __name__ == "__main__":

    from data_tools import claims_df

    results = []

    for claim_id in claims_df["claim_id"]:
        try:
            result = process_claim(claim_id)
        except Exception as e:
            print("Error processing", claim_id, ":", e)
            result = None

        if result:
            results.append(result)

        print("Processed:", claim_id)

        time.sleep(3)
    # Save results to CSV
    results_df = pd.DataFrame(results)
    results_df.to_csv(
        BASE_DIR / "outputs" / "results.csv",
        index=False
        )
    print("Results with AI explanations saved successfully!")
    print("\nCLAIMSURE AGENT SUMMARY")
    print("----------------------")
    print("Total claims processed:", len(results))

    for result in results:
        print(
            result["claim_id"],
            "|",
            result["decision"],
            "| Payout: ₹",
            result["payout"]
        )