from .supervisor import run_investigation


sample_data = {

    "current_sales": 70000,
    "previous_sales": 100000,

    "inventory": [
        {"product": "Laptop", "stock": 0, "minimum_stock": 10},
        {"product": "Headphones", "stock": 5, "minimum_stock": 15}
    ],

    "total_sales": 1000,
    "total_returns": 150,

    "return_reasons": {
        "Damaged Product": 50,
        "Poor Quality": 40
    },

    "promotions": [
        {
            "name": "Winter Sale",
            "actual_sales": 35000,
            "expected_sales": 50000
        }
    ]
}


result = run_investigation(sample_data)

print("\n========== INVESTIGATION RESULT ==========\n")

print(result)