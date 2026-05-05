def run_quality_checks(df):
    issues = []

    if df["order_id"].isnull().any():
        issues.append("Missing order_id found.")

    if df.duplicated(subset=["order_id"]).any():
        issues.append("Duplicate order_id found.")

    if (df["quantity"] < 0).any():
        issues.append("Negative quantity found.")

    if (df["price"] < 0).any():
        issues.append("Negative price found.")

    if df["order_date"].isnull().any():
        issues.append("Missing order_date found.")

    return issues