def generate_report(
    total_spending,
    average_spending,
    highest_category,
    category_data
):
    """
    Generate text report
    """

    with open("reports/expense_report.txt", "w", encoding="utf-8") as file:

        file.write("PERSONAL EXPENSE REPORT\n")

        file.write("===========================\n\n")

        file.write(f"Total Spending: ₹{total_spending}\n")

        file.write(
            f"Average Daily Spending: ₹{average_spending:.2f}\n"
        )

        file.write(
            f"Highest Spending Category: {highest_category}\n\n"
        )

        file.write("Category-wise Spending:\n")

        file.write(str(category_data))

    print("Report generated successfully!")