def category_analysis(df):
    """
    Category-wise spending analysis
    """

    return df.groupby("Category")["Amount"].sum()


def monthly_analysis(df):
    """
    Monthly spending analysis
    """

    return df.groupby("Month")["Amount"].sum()


def payment_method_analysis(df):
    """
    Payment method analysis
    """

    return df.groupby("Payment_Method")["Amount"].sum()


def highest_spending_category(category_data):
    """
    Find highest spending category
    """

    return category_data.idxmax()


def average_daily_spending(df):
    """
    Calculate average daily spending
    """

    return df["Amount"].mean()


def total_spending(df):
    """
    Calculate total spending
    """

    return df["Amount"].sum()