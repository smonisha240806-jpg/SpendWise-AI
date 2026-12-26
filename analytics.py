import pandas as pd


def load_transactions(file_path):
    """Load and prepare transaction data."""

    df = pd.read_csv(file_path)

    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M")

    return df


def get_spending_summary(df):
    """Calculate basic spending statistics."""

    total_spending = df["amount"].sum()
    total_transactions = len(df)

    category_spending = (
        df.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    return {
        "total_spending": total_spending,
        "total_transactions": total_transactions,
        "category_spending": category_spending
    }


def detect_category_increases(df, threshold=25):
    """Detect categories whose spending increased significantly."""

    monthly = df.pivot_table(
        index="category",
        columns="month",
        values="amount",
        aggfunc="sum",
        fill_value=0
    )

    months = sorted(df["month"].unique())

    findings = []

    if len(months) < 2:
        return findings

    previous_month = months[-2]
    current_month = months[-1]

    for category in monthly.index:

        previous = monthly.loc[category, previous_month]
        current = monthly.loc[category, current_month]

        if previous > 0:

            change = ((current - previous) / previous) * 100

            if change >= threshold:

                findings.append({
                    "type": "category_increase",
                    "category": category,
                    "previous_amount": float(previous),
                    "current_amount": float(current),
                    "percentage_change": round(change, 1)
                })

    return findings


def detect_frequent_spending(df, minimum_transactions=3):
    """Detect categories with frequent purchases in the latest month."""

    latest_month = df["month"].max()

    current = df[df["month"] == latest_month]

    frequency = (
        current.groupby("category")
        .agg(
            transaction_count=("amount", "count"),
            total_amount=("amount", "sum")
        )
    )

    findings = []

    for category, row in frequency.iterrows():

        if row["transaction_count"] >= minimum_transactions:

            findings.append({
                "type": "frequent_spending",
                "category": category,
                "transaction_count": int(row["transaction_count"]),
                "total_amount": float(row["total_amount"])
            })

    return findings


def detect_subscriptions(df):
    """Detect merchants appearing in multiple months with similar amounts."""

    findings = []

    merchant_stats = df.groupby("merchant").agg(
        transaction_count=("amount", "count"),
        unique_months=("month", "nunique"),
        average_amount=("amount", "mean"),
        amount_variation=("amount", "std")
    )

    for merchant, row in merchant_stats.iterrows():

        if row["unique_months"] >= 2:

            variation = row["amount_variation"]

            if pd.isna(variation):
                variation = 0

            if variation <= 20:

                findings.append({
                    "type": "subscription",
                    "merchant": merchant,
                    "average_amount": round(
                        float(row["average_amount"]), 2
                    ),
                    "months_detected": int(row["unique_months"])
                })

    return findings


def detect_large_transactions(df):
    """Detect unusually large transactions."""

    average = df["amount"].mean()
    threshold = average * 2.5

    unusual = df[df["amount"] > threshold]

    findings = []

    for _, transaction in unusual.iterrows():

        findings.append({
            "type": "large_transaction",
            "merchant": transaction["merchant"],
            "amount": float(transaction["amount"]),
            "category": transaction["category"],
            "date": str(transaction["date"].date())
        })

    return findings


def run_full_analysis(df):
    """Run all SpendWise detectors."""

    findings = []

    findings.extend(detect_category_increases(df))
    findings.extend(detect_frequent_spending(df))
    findings.extend(detect_subscriptions(df))
    findings.extend(detect_large_transactions(df))

    return findings