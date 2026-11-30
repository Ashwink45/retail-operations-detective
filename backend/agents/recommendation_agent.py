"""Root-cause ranking and recommendation agent."""
"""Supervisor agent for planning investigations and synthesizing findings."""
def generate_recommendations(agent_results):

    recommendations = []

    for result in agent_results:

        agent_name = result.get("agent", "")
        findings = result.get("findings", [])

        for finding in findings:

            text = finding.lower()

            if "sales decreased" in text:

                recommendations.append(
                    "Investigate the products and stores contributing "
                    "to the sales decline."
                )

            elif "out of stock" in text:

                recommendations.append(
                    "Restock the affected products and review replenishment planning."
                )

            elif "low stock" in text:

                recommendations.append(
                    "Review stock levels and consider replenishment."
                )

            elif "high return rate" in text:

                recommendations.append(
                    "Investigate product quality, descriptions, and customer feedback."
                )

            elif "underperformed" in text:

                recommendations.append(
                    "Review the promotion strategy, discount, and customer engagement."
                )

    # Remove duplicate recommendations
    recommendations = list(set(recommendations))

    if not recommendations:

        recommendations.append(
            "Continue monitoring retail performance."
        )

    return {
        "agent": "Recommendation Agent",
        "status": "completed",
        "recommendations": recommendations,
    }
