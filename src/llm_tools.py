import os
from pathlib import Path
from urllib import response
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("NVIDIA_API_KEY")

if not api_key:
    try:
        import streamlit as st
        api_key = st.secrets.get("NVIDIA_API_KEY")
    except Exception:
        api_key = None

if not api_key:
    raise ValueError("NVIDIA API key not found!")

# Connect to NVIDIA API
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=api_key
)

# Test NVIDIA Nemotron
def ask_nemotron(question):

    response = client.chat.completions.create(
        model="nvidia/nemotron-3.5-lightning-30b-a3b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.2,
        max_tokens=1000,
        extra_body={
            "chat_template_kwargs": {
                "enable_thinking": False
            }
        }
    )

    return response.choices[0].message.content


def explain_claim_decision(claim, policy, decision, payout):

    # Identify the actual reason for the decision
    if decision == "REJECT":
        reason = "The policy is not active."

    elif decision == "REQUEST_DOCUMENTS":
        reason = "Required claim documents are missing."

    elif decision == "ESCALATE_MANUAL_REVIEW":
        risk_reasons = []

        if claim["amount_claimed"] > 200000:
            risk_reasons.append("Claim amount exceeds ₹2,00,000")

        if policy["claims_last_12m"] >= 4:
            risk_reasons.append("Four or more claims in the last 12 months")

        if policy["policy_age_days"] < 30:
            risk_reasons.append("Policy is less than 30 days old")

        reason = "; ".join(risk_reasons)

    else:
        reason = "The claim passed all approval rules."

    prompt = f"""
    You are an insurance claim explanation assistant.

    Explain the decision using ONLY the facts below.

    Claim ID: {claim['claim_id']}
    Claim Amount: ₹{claim['amount_claimed']}
    Decision: {decision}
    Payout: ₹{payout}
    Actual Decision Reason: {reason}

    IMPORTANT RULES:
    1. Never invent facts or reasons.
    2. Never change the given decision.
    3. Do not say a claim is denied when the decision is REQUEST_DOCUMENTS.
    4. Do not invent claim types, coverage violations, or missing information.
    5. Explain the actual reason in 2-3 simple sentences.
    """

    return ask_nemotron(prompt)


    


if __name__ == "__main__":

    answer = ask_nemotron(
        "Explain insurance claim processing in two simple sentences."
    )

    print("\nNVIDIA NEMOTRON RESPONSE:")
    print(answer)