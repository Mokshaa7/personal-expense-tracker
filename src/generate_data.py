import pandas as pd
import random
from datetime import datetime, timedelta
import os


# -----------------------------
# Create data folder if missing
# -----------------------------

os.makedirs("data", exist_ok=True)


# -----------------------------
# Configuration
# -----------------------------

NUM_RECORDS = 500

START_DATE = datetime(2025, 1, 1)

END_DATE = datetime(2025, 12, 31)


# -----------------------------
# Expense Categories
# -----------------------------

categories = {
    "Food": (100, 1000),
    "Travel": (50, 3000),
    "Shopping": (200, 10000),
    "Bills": (500, 8000),
    "Entertainment": (100, 5000),
    "Health": (100, 7000),
    "Education": (500, 15000),
    "Rent": (5000, 25000),
    "Groceries": (200, 5000),
    "Subscriptions": (99, 2000)
}


# -----------------------------
# Payment Methods
# -----------------------------

payment_methods = [
    "UPI",
    "Cash",
    "Credit Card",
    "Debit Card",
    "Net Banking"
]


# -----------------------------
# Descriptions
# -----------------------------

descriptions = {
    "Food": [
        "Lunch",
        "Dinner",
        "Snacks",
        "Restaurant",
        "Cafe"
    ],

    "Travel": [
        "Bus Ticket",
        "Train Ticket",
        "Flight",
        "Cab Fare",
        "Fuel"
    ],

    "Shopping": [
        "Clothes",
        "Shoes",
        "Electronics",
        "Accessories",
        "Online Shopping"
    ],

    "Bills": [
        "Electricity Bill",
        "Water Bill",
        "Internet Bill",
        "Mobile Recharge",
        "Gas Bill"
    ],

    "Entertainment": [
        "Movie",
        "Concert",
        "Gaming",
        "Netflix",
        "Party"
    ],

    "Health": [
        "Medicines",
        "Doctor Visit",
        "Gym",
        "Health Checkup",
        "Supplements"
    ],

    "Education": [
        "Books",
        "Course Fee",
        "Online Course",
        "Stationery",
        "Exam Fee"
    ],

    "Rent": [
        "Monthly Rent",
        "Hostel Fee",
        "PG Rent"
    ],

    "Groceries": [
        "Vegetables",
        "Milk",
        "Fruits",
        "Daily Essentials",
        "Supermarket"
    ],

    "Subscriptions": [
        "Spotify",
        "YouTube Premium",
        "Netflix",
        "Cloud Storage",
        "Software Subscription"
    ]
}


# -----------------------------
# Generate Random Date
# -----------------------------

def random_date(start, end):

    delta = end - start

    random_days = random.randint(0, delta.days)

    return start + timedelta(days=random_days)


# -----------------------------
# Generate Expense Records
# -----------------------------

expense_records = []

for _ in range(NUM_RECORDS):

    category = random.choice(list(categories.keys()))

    amount_range = categories[category]

    amount = random.randint(
        amount_range[0],
        amount_range[1]
    )

    payment_method = random.choice(payment_methods)

    description = random.choice(descriptions[category])

    date = random_date(
        START_DATE,
        END_DATE
    ).strftime("%Y-%m-%d")

    expense_records.append({
        "Date": date,
        "Category": category,
        "Amount": amount,
        "Payment_Method": payment_method,
        "Description": description
    })


# -----------------------------
# Create DataFrame
# -----------------------------

df = pd.DataFrame(expense_records)


# -----------------------------
# Sort by Date
# -----------------------------

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values(by="Date")


# -----------------------------
# Save CSV
# -----------------------------

output_path = "data/expenses.csv"

df.to_csv(output_path, index=False)


# -----------------------------
# Success Message
# -----------------------------

print("\nSynthetic expense dataset generated successfully!")

print(f"\nTotal Records: {len(df)}")

print(f"\nDataset saved at: {output_path}")

print("\nSample Data:\n")

print(df.head())