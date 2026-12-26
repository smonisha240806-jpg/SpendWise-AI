def ask_spendwise(question, transactions, findings, agent_decision):
    """
    Answer simple spending questions using
    the user's transaction data.
    """

    question = question.lower().strip()

    # -----------------------------------
    # TOTAL SPENDING
    # -----------------------------------

    if (
        "total" in question
        or "how much did i spend" in question
    ):

        total = transactions["amount"].sum()

        return (
            f"You spent Rs.{total:,.0f} "
            f"across {len(transactions)} transactions."
        )

    # -----------------------------------
    # WHERE DID MY MONEY GO?
    # -----------------------------------

    if (
        "where did" in question
        or "most of my money" in question
        or "highest" in question
    ):

        category_spending = (
            transactions
            .groupby("category")["amount"]
            .sum()
            .sort_values(ascending=False)
        )

        top_category = category_spending.index[0]
        top_amount = category_spending.iloc[0]

        return (
            f"Your highest spending category is "
            f"{top_category} at Rs.{top_amount:,.0f}."
        )

    # -----------------------------------
    # FOOD QUESTIONS
    # -----------------------------------

    if (
        "food" in question
        or "zomato" in question
        or "swiggy" in question
        or "order" in question
    ):

        food = transactions[
            transactions["category"]
            .str.lower()
            .eq("food")
        ]

        food_total = food["amount"].sum()
        food_count = len(food)

        if "can i" in question or "order" in question:

            return (
                f"You have made {food_count} food transactions "
                f"totaling Rs.{food_total:,.0f}. "
                f"Based on your current spending pattern, "
                f"consider limiting your next food order "
                f"or choosing a lower-cost option."
            )

        return (
            f"You spent Rs.{food_total:,.0f} on food "
            f"across {food_count} transactions."
        )

    # -----------------------------------
    # SHOPPING QUESTIONS
    # -----------------------------------

    if "shopping" in question:

        shopping = transactions[
            transactions["category"]
            .str.lower()
            .eq("shopping")
        ]

        amount = shopping["amount"].sum()

        return (
            f"You spent Rs.{amount:,.0f} on shopping. "
            f"SpendWise currently considers shopping "
            f"one of the categories worth monitoring."
        )

    # -----------------------------------
    # SUBSCRIPTION QUESTIONS
    # -----------------------------------

    if (
        "subscription" in question
        or "subscriptions" in question
    ):

        subscriptions = []

        for finding in findings:

            if finding["type"] == "subscription":

                subscriptions.append(
                    f"{finding['merchant']} "
                    f"(about Rs.{finding['average_amount']:,.0f})"
                )

        if subscriptions:

            return (
                "I detected these recurring payments: "
                + ", ".join(subscriptions)
                + "."
            )

        return (
            "I did not detect any recurring subscriptions."
        )

    # -----------------------------------
    # WHAT SHOULD I REDUCE?
    # -----------------------------------

    if (
        "reduce" in question
        or "save" in question
        or "recommend" in question
        or "advice" in question
    ):

        return (
            f"My highest-priority finding is: "
            f"{agent_decision['message']} "
            f"Suggested action: "
            f"{agent_decision['action']}"
        )

    # -----------------------------------
    # DEFAULT ANSWER
    # -----------------------------------

    return (
        "I can answer questions about your total spending, "
        "highest spending category, food spending, shopping, "
        "subscriptions and ways to reduce spending."
    )