from .sales_agent import analyze_sales
from .inventory_agent import analyze_inventory
from .returns_agent import analyze_returns
from .promo_agent import analyze_promotions
from .recommendation_agent import generate_recommendations


def run_investigation(data):

    agent_results = []

    sales_result = analyze_sales(data)
    agent_results.append(sales_result)

    inventory_result = analyze_inventory(data)
    agent_results.append(inventory_result)

    returns_result = analyze_returns(data)
    agent_results.append(returns_result)

    promo_result = analyze_promotions(data)
    agent_results.append(promo_result)

    recommendation_result = generate_recommendations(agent_results)

    return {
        "investigation_status": "completed",
        "agent_results": agent_results,
        "recommendations": recommendation_result
    }