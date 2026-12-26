def generate_recommendation(finding):
    """
    Convert an analytical finding into a
    human-readable SpendWise recommendation.
    """

    finding_type = finding["type"]

    # 1. Category spending increase
    if finding_type == "category_increase":

        category = finding["category"]
        change = finding["percentage_change"]
        previous = finding["previous_amount"]
        current = finding["current_amount"]

        message = (
            f"Your {category} spending increased by "
            f"{change:.1f}% compared with last month. "
            f"You spent Rs.{current:,.0f} this month "
            f"compared with Rs.{previous:,.0f} previously."
        )

        action = (
            f"Consider setting a lower {category} "
            f"budget for next month."
        )

    # 2. Frequent spending
    elif finding_type == "frequent_spending":

        category = finding["category"]
        count = finding["transaction_count"]
        amount = finding["total_amount"]

        message = (
            f"You made {count} {category} transactions "
            f"this month, totaling Rs.{amount:,.0f}."
        )

        action = (
            f"Try reducing one or two {category} "
            f"purchases next week."
        )

    # 3. Subscription
    elif finding_type == "subscription":

        merchant = finding["merchant"]
        amount = finding["average_amount"]

        message = (
            f"{merchant} appears to be a recurring payment "
            f"of approximately Rs.{amount:,.0f}."
        )

        action = (
            "Check whether you still use this subscription "
            "regularly."
        )

    # 4. Large transaction
    elif finding_type == "large_transaction":

        merchant = finding["merchant"]
        amount = finding["amount"]
        category = finding["category"]

        message = (
            f"A large {category} transaction of "
            f"Rs.{amount:,.0f} was detected at {merchant}."
        )

        action = (
            "Review whether this was a planned expense."
        )

    else:

        message = "A spending pattern was detected."
        action = "Review your recent transactions."

    return {
        "message": message,
        "action": action
    }