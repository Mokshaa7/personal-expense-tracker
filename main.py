from src.data_loader import load_expense_data

from src.data_cleaning import clean_data

from src.analysis import (
    category_analysis,
    monthly_analysis,
    payment_method_analysis,
    highest_spending_category,
    average_daily_spending,
    total_spending
)

from src.visualization import (
    category_bar_chart,
    monthly_line_chart,
    payment_pie_chart,
    daily_spending_chart
)

from src.report_generator import generate_report

import os


# Create required folders
os.makedirs("outputs", exist_ok=True)

os.makedirs("reports", exist_ok=True)


# ----------------------------------
# Load Dataset
# ----------------------------------

df = load_expense_data("data/expenses.csv")

print("\nDataset Loaded Successfully!\n")

print(df.head())


# ----------------------------------
# Clean Dataset
# ----------------------------------

df = clean_data(df)

print("\nDataset Cleaned Successfully!\n")


# ----------------------------------
# Perform Analysis
# ----------------------------------

category_data = category_analysis(df)

monthly_data = monthly_analysis(df)

payment_data = payment_method_analysis(df)

highest_category = highest_spending_category(category_data)

average_spending = average_daily_spending(df)

total = total_spending(df)


# ----------------------------------
# Print Analysis
# ----------------------------------

print("\nCategory-wise Spending:\n")

print(category_data)

print("\nMonthly Spending:\n")

print(monthly_data)

print("\nPayment Method Analysis:\n")

print(payment_data)

print(f"\nHighest Spending Category: {highest_category}")

print(f"\nAverage Daily Spending: ₹{average_spending:.2f}")

print(f"\nTotal Spending: ₹{total}")


# ----------------------------------
# Generate Visualizations
# ----------------------------------

category_bar_chart(category_data)

monthly_line_chart(monthly_data)

payment_pie_chart(payment_data)

daily_spending_chart(df)

print("\nCharts Generated Successfully!")


# ----------------------------------
# Generate Report
# ----------------------------------

generate_report(
    total,
    average_spending,
    highest_category,
    category_data
)

print("\nProject Executed Successfully!")