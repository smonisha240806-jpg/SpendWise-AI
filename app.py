from src.analytics import (
    load_transactions,
    get_spending_summary,
    run_full_analysis
)
from src.recommender import generate_recommendation
from src.agent import run_agent

transactions = load_transactions(
    "data/transactions.csv"
)

summary = get_spending_summary(transactions)

print("=" * 50)
print("                 SPENDWISE AI")
print("=" * 50)

print(
    f"\nTotal Spending: "
    f"Rs.{summary['total_spending']:,.2f}"
)

print(
    f"Total Transactions: "
    f"{summary['total_transactions']}"
)

print("\nCATEGORY SPENDING")

print(summary["category_spending"])

print("\n" + "=" * 50)
print("SPENDWISE DETECTED INSIGHTS")
print("=" * 50)

findings = run_full_analysis(transactions)

for number, finding in enumerate(findings, start=1):

    recommendation = generate_recommendation(finding)

    print(f"\nInsight {number}")
    print("-" * 40)

    print(recommendation["message"])

    print(
        "Suggested Action:",
        recommendation["action"]
    )
    print("\n" + "=" * 50)
print("SPENDWISE AGENT DECISION")
print("=" * 50)

agent_decision = run_agent(findings)

print("\nMost Important Insight:")
print(agent_decision["message"])

print("\nRecommended Action:")
print(agent_decision["action"])

print(
    "\nPriority Score:",
    agent_decision["priority"]
)