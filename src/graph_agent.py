
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from data_tools import get_claim, get_policy
from decision_rules import apply_rules
from payout import calculate_payout
from review_tools import create_review_ticket
from logging_tools import log_decision
from llm_tools import explain_claim_decision

# Define the information shared between graph nodes
class ClaimState(TypedDict):
    claim_id: str
    claim: dict
    policy: dict
    decision: str
    payout: float
    explanation: str

# Node 1: Get claim details
def get_claim_node(state: ClaimState):

    claim = get_claim(state["claim_id"])

    return {
        "claim": claim
    }


# Node 2: Get policy details
def get_policy_node(state: ClaimState):

    policy = get_policy(
        state["claim"]["policy_id"]
    )

    return {
        "policy": policy
    }

# Node 3: Apply insurance decision rules
def decision_node(state: ClaimState):

    decision = apply_rules(
        state["claim"],
        state["policy"]
    )

    return {
        "decision": decision
    }


# Node 4: Calculate claim payout
def payout_node(state: ClaimState):

    if state["decision"] == "APPROVE":

        payout = calculate_payout(
            state["claim"],
            state["policy"]
        )

    else:
        payout = 0

    return {
        "payout": payout
    }

# Node 5: Create manual review ticket
def review_node(state: ClaimState):

    if state["decision"] == "ESCALATE_MANUAL_REVIEW":

        create_review_ticket(
            state["claim"],
            state["policy"],
            "Claim requires manual review"
        )

    return {}


# Node 6: Generate AI explanation
def explanation_node(state: ClaimState):

    explanation = explain_claim_decision(
        state["claim"],
        state["policy"],
        state["decision"],
        state["payout"]
    )

    return {
        "explanation": explanation
    }

# Node 7: Log final claim decision
def logging_node(state: ClaimState):

    log_decision(
        state["claim"],
        state["decision"],
        state["payout"]
    )

    return {}

# Build the LangGraph workflow
workflow = StateGraph(ClaimState)

# Register all nodes
workflow.add_node("get_claim", get_claim_node)
workflow.add_node("get_policy", get_policy_node)
workflow.add_node("decision", decision_node)
workflow.add_node("payout", payout_node)
workflow.add_node("review", review_node)
workflow.add_node("explanation", explanation_node)
workflow.add_node("logging", logging_node)

# Connect nodes in order
workflow.add_edge(START, "get_claim")
workflow.add_edge("get_claim", "get_policy")
workflow.add_edge("get_policy", "decision")
workflow.add_edge("decision", "payout")
workflow.add_edge("payout", "review")
workflow.add_edge("review", "explanation")
workflow.add_edge("explanation", "logging")
workflow.add_edge("logging", END)

# Compile the workflow
claim_graph = workflow.compile()

# Function to process a claim using LangGraph
def process_claim_with_graph(claim_id):

    initial_state = {
        "claim_id": claim_id
    }

    result = claim_graph.invoke(initial_state)

    return {
        "claim_id": result["claim_id"],
        "decision": result["decision"],
        "payout": result["payout"],
        "explanation": result["explanation"]
    }

# Process all claims using LangGraph
def process_all_claims():

    import pandas as pd
    from data_tools import claims_df, BASE_DIR
    import time

    results = []

    for claim_id in claims_df["claim_id"]:

        try:
            result = process_claim_with_graph(claim_id)
            results.append(result)

            print("Processed:", claim_id)

            time.sleep(3)

        except Exception as e:
            print("Error processing", claim_id, ":", e)

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        BASE_DIR / "outputs" / "langgraph_results.csv",
        index=False
    )

    print("\nLANGGRAPH PROCESSING SUMMARY")
    print("----------------------------")
    print("Successfully processed:", len(results))
    print("Total claims:", len(claims_df))
    print("Results saved to langgraph_results.csv")


# Test the LangGraph agent
if __name__ == "__main__":
    process_all_claims()