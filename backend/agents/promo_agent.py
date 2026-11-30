"""Promotion effectiveness agent."""
def analyze_promotions(data):

    findings = []
    evidence = {}

    promotions = data.get("promotions", [])

    if not promotions:

        return {
            "agent": "Promotion Agent",
            "status": "unable to analyze",
            "findings": ["Promotion data is missing."],
            "evidence": {},
        }

    for promotion in promotions:

        name = promotion.get("name", "Unknown Promotion")

        actual_sales = promotion.get("actual_sales", 0)
        expected_sales = promotion.get("expected_sales", 0)

        evidence[name] = {
            "actual_sales": actual_sales,
            "expected_sales": expected_sales,
        }

        if expected_sales <= 0:

            findings.append(
                f"{name}: expected sales data is invalid."
            )

            continue

        performance = (
            (actual_sales - expected_sales) / expected_sales
        ) * 100

        evidence[name]["performance_change"] = round(performance, 2)

        if performance < -10:

            findings.append(
                f"{name} underperformed by {abs(performance):.2f}%."
            )

        elif performance > 10:

            findings.append(
                f"{name} exceeded expected sales by {performance:.2f}%."
            )

        else:

            findings.append(
                f"{name} performed close to expected sales."
            )

    return {
        "agent": "Promotion Agent",
        "status": "completed",
        "findings": findings,
        "evidence": evidence,
    }
