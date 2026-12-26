import streamlit as st
import pandas as pd

from src.analytics import (
    load_transactions,
    run_full_analysis
)

from src.agent import run_agent
from src.recommender import generate_recommendation
from src.memory import save_feedback, get_feedback_summary
from src.chat import ask_spendwise


# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="SpendWise AI",
    page_icon="💰",
    layout="wide"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("💰 SpendWise AI")

st.subheader("Where Did My Money Even Go?")

st.write(
    "An Agentic AI Spending Intelligence Assistant "
    "that detects spending patterns and recommends actions."
)

st.divider()


# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

st.header("📂 Upload Transactions")

uploaded_file = st.file_uploader(
    "Upload your transaction CSV file",
    type=["csv"]
)


# --------------------------------------------------
# LOAD TRANSACTIONS
# --------------------------------------------------

if uploaded_file is not None:

    try:

        transactions = pd.read_csv(uploaded_file)

        # Clean column names
        transactions.columns = (
            transactions.columns
            .str.strip()
            .str.lower()
        )

        # Required columns
        required_columns = {
            "date",
            "merchant",
            "category",
            "amount"
        }

        missing_columns = (
            required_columns
            - set(transactions.columns)
        )

        if missing_columns:

            st.error(
                "The uploaded CSV is missing these columns: "
                + ", ".join(sorted(missing_columns))
            )

            st.info(
                "Your CSV must contain: "
                "date, merchant, category, amount"
            )

            st.stop()

        # Convert date safely
        transactions["date"] = pd.to_datetime(
            transactions["date"],
            errors="coerce"
        )

        # Convert amount safely
        transactions["amount"] = pd.to_numeric(
            transactions["amount"],
            errors="coerce"
        )

        # Remove invalid rows
        transactions = transactions.dropna(
            subset=[
                "date",
                "merchant",
                "category",
                "amount"
            ]
        ).copy()

        if transactions.empty:

            st.error(
                "The uploaded CSV does not contain "
                "any valid transactions."
            )

            st.stop()

        # IMPORTANT FIX:
        # analytics.py needs this column
        transactions["month"] = (
            transactions["date"]
            .dt.to_period("M")
            .astype(str)
        )

        st.success(
            "Transaction file uploaded successfully!"
        )

    except Exception as error:

        st.error(
            "SpendWise could not read this CSV file."
        )

        st.write(
            "Please make sure the file contains "
            "date, merchant, category and amount columns."
        )

        st.write(
            f"Technical details: {error}"
        )

        st.stop()


else:

    st.info(
        "No file uploaded. Showing the SpendWise sample dataset."
    )

    transactions = load_transactions(
        "data/transactions.csv"
    )


# --------------------------------------------------
# BASIC ANALYSIS
# --------------------------------------------------

total_spending = transactions["amount"].sum()

total_transactions = len(transactions)

category_spending = (
    transactions
    .groupby("category")["amount"]
    .sum()
    .sort_values(ascending=False)
)

top_category = category_spending.idxmax()


# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

st.header("📊 Spending Overview")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Total Spending",
        f"₹{total_spending:,.0f}"
    )


with col2:

    st.metric(
        "Transactions",
        total_transactions
    )


with col3:

    st.metric(
        "Top Category",
        top_category
    )


st.divider()


# --------------------------------------------------
# CATEGORY ANALYSIS
# --------------------------------------------------

st.header("💳 Where Your Money Went")

st.bar_chart(
    category_spending
)

st.dataframe(
    category_spending.rename("Amount"),
    use_container_width=True
)


# --------------------------------------------------
# RUN SPENDWISE ANALYTICS
# --------------------------------------------------

findings = run_full_analysis(
    transactions
)


st.divider()


# --------------------------------------------------
# AGENT DECISION
# --------------------------------------------------

st.header("🤖 SpendWise Agent")

agent_decision = run_agent(
    findings
)


if agent_decision["status"] == "alert":

    st.warning(
        "Important spending pattern detected"
    )

    st.subheader(
        "Most Important Insight"
    )

    st.write(
        agent_decision["message"]
    )

    st.subheader(
        "Recommended Action"
    )

    st.success(
        agent_decision["action"]
    )

    st.write(
        f"Priority Score: "
        f"**{agent_decision['priority']} / 100**"
    )

    st.write(
        "Was this recommendation useful?"
    )

    feedback_col1, feedback_col2 = st.columns(2)


    with feedback_col1:

        if st.button("👍 Useful"):

            save_feedback(
                agent_decision["finding"],
                "useful"
            )

            st.success(
                "Feedback saved successfully!"
            )


    with feedback_col2:

        if st.button("👎 Not Useful"):

            save_feedback(
                agent_decision["finding"],
                "not_useful"
            )

            st.info(
                "Feedback saved. SpendWise will remember "
                "that this recommendation was not useful."
            )


else:

    st.success(
        "Your spending currently looks stable. "
        "No major issue was detected."
    )


# --------------------------------------------------
# FEEDBACK MEMORY
# --------------------------------------------------

st.divider()

st.header("🧠 SpendWise Memory")

feedback_summary = get_feedback_summary()

memory_col1, memory_col2, memory_col3 = st.columns(3)


with memory_col1:

    st.metric(
        "Total Feedback",
        feedback_summary["total_feedback"]
    )


with memory_col2:

    st.metric(
        "Useful",
        feedback_summary["useful"]
    )


with memory_col3:

    st.metric(
        "Not Useful",
        feedback_summary["not_useful"]
    )


# --------------------------------------------------
# ALL DETECTED INSIGHTS
# --------------------------------------------------

st.divider()

st.header("🔍 Other Detected Insights")


if findings:

    for number, finding in enumerate(
        findings,
        start=1
    ):

        recommendation = generate_recommendation(
            finding
        )

        with st.expander(
            f"Insight {number}: "
            f"{finding['type'].replace('_', ' ').title()}"
        ):

            st.write(
                recommendation["message"]
            )

            st.write(
                "**Suggested Action:**"
            )

            st.write(
                recommendation["action"]
            )


else:

    st.info(
        "No additional spending patterns were detected."
    )


# --------------------------------------------------
# ASK SPENDWISE
# --------------------------------------------------

st.divider()

st.header("💬 Ask SpendWise")

st.write(
    "Ask a question about your spending."
)

user_question = st.text_input(
    "For example: Where did most of my money go?"
)


if st.button("Ask SpendWise"):

    if user_question.strip():

        answer = ask_spendwise(
            user_question,
            transactions,
            findings,
            agent_decision
        )

        st.info(answer)

    else:

        st.warning(
            "Please enter a question first."
        )


# --------------------------------------------------
# TRANSACTION DATA
# --------------------------------------------------

st.divider()

st.header("📋 Transaction History")

st.dataframe(
    transactions,
    use_container_width=True
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "SpendWise AI — Financial awareness assistant. "
    "It does not provide investment or financial advice."
)