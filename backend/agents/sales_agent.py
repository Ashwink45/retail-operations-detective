"""Sales analysis agent."""
def analyze_sales(data):

    findings = []

    current_sales = data.get("current_sales", 0)
    previous_sales = data.get("previous_sales", 0)

    if previous_sales == 0:
        return {
            "agent": "Sales Agent",
            "status": "Unable to compare",
            "findings": ["Previous sales data is missing or zero."],
            "evidence": {},
        }

    percentage_change = (
        (current_sales - previous_sales) / previous_sales
    ) * 100

    evidence = {
        "current_sales": current_sales,
        "previous_sales": previous_sales,
        "percentage_change": round(percentage_change, 2),
    }

    if percentage_change < -10:

        findings.append(
            f"Sales decreased by {abs(percentage_change):.2f}%."
        )

    elif percentage_change > 10:

        findings.append(
            f"Sales increased by {percentage_change:.2f}%."
        )

    else:

        findings.append("Sales performance is relatively stable.")

    return {
        "agent": "Sales Agent",
        "status": "completed",
        "findings": findings,
        "evidence": evidence,
    }