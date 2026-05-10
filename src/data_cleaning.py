import pandas as pd


def clean_data(df):
    """
    Clean and preprocess expense data
    """

    # Remove missing values
    df.dropna(inplace=True)

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Extract month name
    df["Month"] = df["Date"].dt.month_name()

    return df