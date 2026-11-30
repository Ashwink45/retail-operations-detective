"""Inventory management agent."""
def analyze_inventory(data):

    findings = []
    evidence = {}

    inventory = data.get("inventory", [])

    if not inventory:

        return {
            "agent": "Inventory Agent",
            "status": "unable to analyze",
            "findings": ["Inventory data is missing."],
            "evidence": {},
        }

    for product in inventory:

        product_name = product.get("product", "Unknown Product")
        stock = product.get("stock", 0)
        minimum_stock = product.get("minimum_stock", 10)

        evidence[product_name] = {
            "stock": stock,
            "minimum_stock": minimum_stock,
        }

        if stock == 0:

            findings.append(
                f"{product_name} is out of stock."
            )

        elif stock <= minimum_stock:

            findings.append(
                f"{product_name} has low stock ({stock} units)."
            )

    if not findings:

        findings.append("No low-stock or out-of-stock products detected.")

    return {
        "agent": "Inventory Agent",
        "status": "completed",
        "findings": findings,
        "evidence": evidence,
    }