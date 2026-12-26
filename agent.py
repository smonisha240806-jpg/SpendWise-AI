from src.recommender import generate_recommendation
from src.memory import get_feedback_summary


def calculate_priority(finding):
    """
    Give each finding a priority score.
    Higher score = more important.
    """

    finding_type = finding["type"]

    if finding_type == "category_increase":
        change = finding["percentage_change"]

        if change >= 50:
            return 100
        elif change >= 25:
            return 80

        return 50

    elif finding_type == "frequent_spending":
        count = finding["transaction_count"]

        if count >= 6:
            return 75
        elif count >= 4:
            return 60

        return 40

    elif finding_type == "subscription":
        return 45

    elif finding_type == "large_transaction":
        return 65

    return 20


def adjust_priority_with_memory(priority):
    """
    Adjust the agent's priority score
    using previous user feedback.
    """

    feedback = get_feedback_summary()

    total = feedback.get("total_feedback", 0)
    useful = feedback.get("useful", 0)
    not_useful = feedback.get("not_useful", 0)

    # If there is no previous feedback,
    # keep the original priority.
    if total == 0:
        return priority

    # If previous recommendations were mostly useful,
    # slightly increase the agent's confidence.
    if useful > not_useful:
        priority += 5

    # If previous recommendations were mostly not useful,
    # reduce the agent's confidence.
    elif not_useful > useful:
        priority -= 10

    # Priority must stay between 0 and 100.
    priority = max(0, min(priority, 100))

    return priority


def prioritize_findings(findings):
    """
    Calculate priority for every finding
    and sort the findings from highest
    priority to lowest priority.
    """

    scored_findings = []

    for finding in findings:

        score = calculate_priority(finding)

        # NEW:
        # Check previous user feedback before
        # deciding the final priority.
        score = adjust_priority_with_memory(score)

        scored_findings.append({
            "finding": finding,
            "priority": score
        })

    scored_findings.sort(
        key=lambda item: item["priority"],
        reverse=True
    )

    return scored_findings


def run_agent(findings):
    """
    SpendWise Agent

    1. Receives detected spending patterns
    2. Calculates their importance
    3. Checks previous feedback memory
    4. Prioritizes the findings
    5. Selects the most important finding
    6. Generates a recommendation
    """

    if not findings:
        return {
            "status": "no_alert",
            "message": "No important spending issues detected.",
            "action": "Keep following your current spending pattern.",
            "priority": 0
        }

    # Prioritize all detected findings
    prioritized = prioritize_findings(findings)

    # Select the most important finding
    most_important = prioritized[0]

    finding = most_important["finding"]
    priority = most_important["priority"]

    # Generate recommendation
    recommendation = generate_recommendation(finding)

    return {
        "status": "alert",
        "finding": finding,
        "message": recommendation["message"],
        "action": recommendation["action"],
        "priority": priority
    }