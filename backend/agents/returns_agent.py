"""Returns investigation agent."""
def analyze_returns(data):

    findings = []
    evidence = {}

    total_sales = data.get("total_sales", 0)
    total_returns = data.get("total_returns", 0)

    if total_sales <= 0:

        return {
            "agent": "Returns Agent",
            "status": "unable to analyze",
            "findings": ["Sales data is missing or invalid."],
            "evidence": {},
        }

    return_rate = (total_returns / total_sales) * 100

    evidence = {
        "total_sales": total_sales,
        "total_returns": total_returns,
        "return_rate": round(return_rate, 2),
    }

    if return_rate > 10:

        findings.append(
            f"High return rate detected: {return_rate:.2f}%."
        )

    else:

        findings.append(
            f"Return rate is {return_rate:.2f}%."
        )

    return_reasons = data.get("return_reasons", {})

    for reason, count in return_reasons.items():

        findings.append(
            f"{count} returns were recorded for reason: {reason}."
        )

    return {
        "agent": "Returns Agent",
        "status": "completed",
        "findings": findings,
        "evidence": evidence,
    }