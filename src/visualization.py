import matplotlib.pyplot as plt


def category_bar_chart(category_data):

    plt.figure(figsize=(8, 5))

    category_data.plot(kind='bar')

    plt.title("Category-wise Spending")

    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("outputs/category_bar_chart.png")

    plt.close()


def monthly_line_chart(monthly_data):

    plt.figure(figsize=(8, 5))

    monthly_data.plot(kind='line', marker='o')

    plt.title("Monthly Spending Trend")

    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("outputs/monthly_trend.png")

    plt.close()


def payment_pie_chart(payment_data):

    plt.figure(figsize=(6, 6))

    payment_data.plot(kind='pie', autopct='%1.1f%%')

    plt.ylabel("")

    plt.title("Payment Method Usage")

    plt.tight_layout()

    plt.savefig("outputs/payment_pie_chart.png")

    plt.close()


def daily_spending_chart(df):

    daily_data = df.groupby("Date")["Amount"].sum()

    plt.figure(figsize=(10, 5))

    daily_data.plot(kind='line', marker='o')

    plt.title("Daily Spending Trend")

    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("outputs/daily_trend.png")

    plt.close()