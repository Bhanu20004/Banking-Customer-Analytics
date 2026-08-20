"""
cleaning.py

Functions for loading, cleaning, and saving
the banking customer dataset.
"""

import pandas as pd


def load_data(file_path):
    """
    Load a CSV file.
    """
    return pd.read_csv(file_path)


def standardize_columns(df):
    """
    Standardize column names.
    """
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


def rename_columns(df):
    """
    Rename columns using descriptive names.
    """

    column_mapping = {
        "rownumber": "row_number",
        "customerid": "customer_id",
        "creditscore": "credit_score",
        "numofproducts": "num_of_products",
        "hascrcard": "has_credit_card",
        "isactivemember": "is_active_member",
        "estimatedsalary": "estimated_salary"
    }

    return df.rename(columns=column_mapping)


def remove_unnecessary_columns(df):
    """
    Remove columns not required for analysis.
    """

    columns_to_drop = [
        "row_number",
        "customer_id",
        "surname"
    ]

    existing = [
        column
        for column in columns_to_drop
        if column in df.columns
    ]

    return df.drop(columns=existing)


def missing_values(df):
    """
    Return missing values for each column.
    """
    return df.isnull().sum()


def duplicate_rows(df):
    """
    Return duplicate row count.
    """
    return df.duplicated().sum()


def clean_dataset(df):
    """
    Execute the complete cleaning pipeline.
    """

    df = standardize_columns(df)
    df = rename_columns(df)
    df = remove_unnecessary_columns(df)

    return df


def save_dataset(df, output_path):
    """
    Save cleaned dataset.
    """
    df.to_csv(output_path, index=False)