
import streamlit as st
import sys
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR / "src"))

from graph_agent import process_claim_with_graph
from data_tools import claims_df, get_policy

st.set_page_config(
    page_title="ClaimSure | Insurance AI",
    page_icon="🛡️",
    layout="wide"
)

# Custom styling

# Custom Dark Theme
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0b1120;
    color: #f8fafc;
}

/* Main content */
.block-container {
    padding-top: 2rem;
}

/* All normal text */
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp div {
    color: #e2e8f0;
}

/* Headings */
h1, h2, h3, h4 {
    color: #ffffff !important;
    font-weight: 700 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111c32;
}

section[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #17243b;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #334765;
}

div[data-testid="stMetric"] label {
    color: #93c5fd !important;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* Buttons */
.stButton > button {
    background-color: #2563eb;
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    border: 1px solid #60a5fa;
}

/* Input fields */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #17243b;
    color: #ffffff !important;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #334765;
    border-radius: 10px;
}

/* Expanders */
.streamlit-expanderHeader {
    background-color: #17243b;
    color: white !important;
}

/* Captions */
.stCaption {
    color: #94a3b8 !important;
}

/* Divider */
hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# Header
st.title("🛡️ ClaimSure")
st.caption("AI-powered Insurance Claim Triage & Decision Support")

st.divider()

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Choose a section",
    ["Dashboard", "Process Claim", "Claim History", "Data Explorer"]
    )

# Dashboard

# Dashboard
if page == "Dashboard":

    st.subheader("📊 Claims Dashboard")

    # Basic statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Claims", len(claims_df))

    with col2:
        st.metric(
            "Total Claim Amount",
            f"₹{claims_df['amount_claimed'].sum():,.0f}"
        )

    with col3:
        st.metric(
            "Average Claim Amount",
            f"₹{claims_df['amount_claimed'].mean():,.0f}"
        )

    st.divider()

    # Decision overview
    st.subheader("📈 Claim Decision Overview")

    RESULTS_FILE = BASE_DIR / "outputs" / "langgraph_results.csv"

    if RESULTS_FILE.exists():

        results_df = pd.read_csv(RESULTS_FILE)
        counts = results_df["decision"].value_counts()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Approved", counts.get("APPROVE", 0))

        with col2:
            st.metric("Rejected", counts.get("REJECT", 0))

        with col3:
            st.metric(
                "Manual Review",
                counts.get("ESCALATE_MANUAL_REVIEW", 0)
            )

        with col4:
            st.metric(
                "Documents Needed",
                counts.get("REQUEST_DOCUMENTS", 0)
            )
            
            st.subheader("📊 Decision Distribution")

            chart_data = counts.rename(index={
            "APPROVE": "Approved",
            "REJECT": "Rejected",
            "ESCALATE_MANUAL_REVIEW": "Manual Review",
            "REQUEST_DOCUMENTS": "Docs Needed"
            })

            st.bar_chart(
            chart_data,
            horizontal=True
            )


    else:
        st.info("Process claims with LangGraph to see decision statistics.")

    st.divider()

    # Claims by type
    st.subheader("Claims by Type")

    claim_counts = claims_df["claim_type"].value_counts()
    st.bar_chart(claim_counts)

    st.divider()

    # Recent claims
    st.subheader("Recent Claims")

    st.dataframe(
        claims_df.head(10),
        use_container_width=True,
        hide_index=True
    )

elif page == "Process Claim":

    st.subheader("🔍 Process an Insurance Claim")

    claim_ids = claims_df["claim_id"].tolist()

    selected_claim = st.selectbox(
        "Select Claim ID",
        claim_ids
    )

    claim = claims_df[
        claims_df["claim_id"] == selected_claim
    ].iloc[0].to_dict()

    policy = get_policy(claim["policy_id"])

    st.subheader("Claim Information")

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"**Claim ID:** {claim['claim_id']}")
        st.write(f"**Claim Type:** {claim['claim_type']}")
        st.write(f"**Claim Amount:** ₹{claim['amount_claimed']:,.0f}")

    with col2:
        st.info(f"**Policy ID:** {policy['policy_id']}")
        st.write(f"**Customer:** {policy['customer_name']}")
        st.write(f"**Documents Attached:** {claim['documents_attached']}")

    with st.expander("View Policy Details"):
        st.write(f"**Plan:** {policy['plan']}")
        st.write(f"**Policy Status:** {policy['status']}")
        st.write(f"**Coverage Limit:** ₹{policy['coverage_limit']:,.0f}")
        st.write(f"**Deductible:** ₹{policy['deductible']:,.0f}")
        st.write(f"**Claims in Last 12 Months:** {policy['claims_last_12m']}")
        st.write(f"**Policy Age:** {policy['policy_age_days']} days")

    st.divider()

    if st.button("🚀 Process Claim with AI", type="primary"):

        try:
            with st.spinner("AI agent is analyzing the claim..."):
                result = process_claim_with_graph(selected_claim)

            st.session_state["claim_result"] = result

        except Exception as e:
            st.error(f"Processing failed: {e}")

    # Display result
    if "claim_result" in st.session_state:

        result = st.session_state["claim_result"]

        if result["claim_id"] == selected_claim:

            st.divider()
            st.subheader("🤖 AI Processing Result")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Final Decision", result["decision"])

            with col2:
                st.metric(
                    "Approved Payout",
                    f"₹{result['payout']:,.0f}"
                )

            decision = result["decision"]

            if decision == "APPROVE":
                st.success("✅ Claim Approved")

            elif decision == "REJECT":
                st.error("❌ Claim Rejected")

            elif decision == "REQUEST_DOCUMENTS":
                st.warning("📄 Additional Documents Required")

            else:
                st.info("⚠️ Manual Review Required")

            st.subheader("AI Explanation")
            st.write(result["explanation"])




# Claim History
elif page == "Claim History":

    st.subheader("📜 Claim Processing History")

    RESULTS_FILE = BASE_DIR / "outputs" / "langgraph_results.csv"

    if RESULTS_FILE.exists():

        history_df = pd.read_csv(RESULTS_FILE)

        st.metric("Total Processed Claims", len(history_df))

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="⬇️ Download Claim History",
            data=history_df.to_csv(index=False),
            file_name="ClaimSure_History.csv",
            mime="text/csv"
        )

    else:
        st.info("No claim processing history available yet.")

# Data Explorer
elif page == "Data Explorer":

    st.subheader("📁 Claims Data Explorer")

    search = st.text_input(
        "Search by Claim ID or Policy ID"
    )

    filtered_df = claims_df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df["claim_id"].astype(str).str.contains(
                search, case=False
            )
            |
            filtered_df["policy_id"].astype(str).str.contains(
                search, case=False
            )
        ]

    claim_types = st.multiselect(
        "Filter by Claim Type",
        options=claims_df["claim_type"].unique(),
        default=claims_df["claim_type"].unique()
    )

    filtered_df = filtered_df[
        filtered_df["claim_type"].isin(claim_types)
    ]

    st.write(f"Showing {len(filtered_df)} claims")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )


# Additional dark table styling
st.markdown("""
<style>
[data-testid="stDataFrame"] * {
    color: #f8fafc !important;
}

[data-testid="stTable"] {
    color: #f8fafc !important;
}

[data-testid="stTextInput"] input {
    color: #ffffff !important;
    background-color: #17243b !important;
}

[data-baseweb="select"] * {
    color: #ffffff !important;
}

[data-testid="stAlert"] p {
    color: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)
