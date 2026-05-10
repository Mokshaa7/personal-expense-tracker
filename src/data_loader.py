import pandas as pd


def load_expense_data(file_path):
    """
    Load expense CSV file into pandas DataFrame
    """

    df = pd.read_csv(file_path)

    return df