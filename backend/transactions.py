import random
from datetime import datetime, timedelta
from typing import List, Dict

def generate_transactions(months: int = 3) -> List[Dict]:
    """Generate simulated realistic transaction data."""
    random.seed(42)

    transactions = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=months * 30)

    # Define spending patterns
    spending_patterns = {
        "Food & Dining": {
            "merchants": ["Whole Foods", "Chipotle", "Starbucks", "McDonald's", "Local Restaurant", "DoorDash", "Uber Eats", "Trader Joe's"],
            "amount_range": (8, 120),
            "frequency_per_month": 20,
        },
        "Transportation": {
            "merchants": ["Uber", "Lyft", "Shell Gas", "Chevron", "Metro Card", "Parking Meter"],
            "amount_range": (5, 80),
            "frequency_per_month": 15,
        },
        "Shopping": {
            "merchants": ["Amazon", "Target", "Walmart", "Best Buy", "Zara", "H&M", "Costco"],
            "amount_range": (15, 250),
            "frequency_per_month": 8,
        },
        "Entertainment": {
            "merchants": ["Netflix", "Spotify", "Cinema", "Steam", "AMC Theaters", "Apple iTunes"],
            "amount_range": (10, 80),
            "frequency_per_month": 6,
        },
        "Utilities": {
            "merchants": ["Electric Company", "Water Bill", "Internet Provider", "Phone Bill", "Gas Company"],
            "amount_range": (40, 200),
            "frequency_per_month": 2,
        },
        "Healthcare": {
            "merchants": ["CVS Pharmacy", "Walgreens", "Doctor's Office", "Dental Care", "Gym Membership"],
            "amount_range": (20, 200),
            "frequency_per_month": 3,
        },
        "Housing": {
            "merchants": ["Rent Payment", "Home Depot", "IKEA", "Maintenance"],
            "amount_range": (50, 1800),
            "frequency_per_month": 2,
        },
    }

    current_date = start_date
    while current_date <= end_date:
        for category, pattern in spending_patterns.items():
            # Probabilistically generate transactions
            daily_prob = pattern["frequency_per_month"] / 30
            if random.random() < daily_prob:
                merchant = random.choice(pattern["merchants"])
                amount = round(random.uniform(*pattern["amount_range"]), 2)

                transactions.append({
                    "id": len(transactions) + 1,
                    "date": current_date.strftime("%Y-%m-%d"),
                    "merchant": merchant,
                    "category": category,
                    "amount": -amount,  # negative = expense
                    "type": "debit"
                })

        current_date += timedelta(days=1)

    # Add monthly income
    income_date = start_date
    while income_date <= end_date:
        if income_date.day == 1 or income_date.day == 15:
            transactions.append({
                "id": len(transactions) + 1,
                "date": income_date.strftime("%Y-%m-%d"),
                "merchant": "Employer Direct Deposit",
                "category": "Income",
                "amount": 3200.00,
                "type": "credit"
            })
        income_date += timedelta(days=1)

    # Sort by date descending
    transactions.sort(key=lambda x: x["date"], reverse=True)

    return transactions


def get_spending_summary(transactions: List[Dict]) -> Dict:
    """Summarize spending by category."""
    summary = {}
    total_income = 0
    total_expenses = 0

    for txn in transactions:
        if txn["type"] == "credit":
            total_income += txn["amount"]
        else:
            category = txn["category"]
            if category not in summary:
                summary[category] = 0
            summary[category] += abs(txn["amount"])
            total_expenses += abs(txn["amount"])

    return {
        "by_category": {k: round(v, 2) for k, v in sorted(summary.items(), key=lambda x: x[1], reverse=True)},
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "net": round(total_income - total_expenses, 2)
    }
