"""
analysis.py

This module contains reusable functions for performing
exploratory data analysis on the banking customer dataset.
"""

import pandas as pd


def dataset_summary(df):
    """
    Return a summary of the dataset.
    """
    summary = {
        "Number of Rows": df.shape[0],
        "Number of Columns": df.shape[1],
        "Missing Values": df.isnull().sum().sum(),
        "Duplicate Rows": df.duplicated().sum()
    }

    return summary


def customer_churn_rate(df):
    """
    Calculate the overall customer churn rate.
    """
    return round(df["exited"].mean() * 100, 2)


def customers_by_geography(df):
    """
    Count customers in each geographical region.
    """
    return (
        df["geography"]
        .value_counts()
    )


def customers_by_gender(df):
    """
    Count customers by gender.
    """
    return (
        df["gender"]
        .value_counts()
    )


def average_customer_age(df):
    """
    Calculate the average customer age.
    """
    return round(df["age"].mean(), 2)


def average_credit_score(df):
    """
    Calculate the average customer credit score.
    """
    return round(df["credit_score"].mean(), 2)


def average_account_balance(df):
    """
    Calculate the average account balance.
    """
    return round(df["balance"].mean(), 2)


def average_estimated_salary(df):
    """
    Calculate the average estimated salary.
    """
    return round(df["estimated_salary"].mean(), 2)


def product_usage_distribution(df):
    """
    Count customers by number of banking products.
    """
    return (
        df["num_of_products"]
        .value_counts()
        .sort_index()
    )


def customer_activity_distribution(df):
    """
    Count active and inactive customers.
    """
    activity = (
        df["is_active_member"]
        .value_counts()
        .rename({
            0: "Inactive",
            1: "Active"
        })
    )

    return activity


def credit_card_distribution(df):
    """
    Count customers with and without credit cards.
    """
    cards = (
        df["has_credit_card"]
        .value_counts()
        .rename({
            0: "No Credit Card",
            1: "Has Credit Card"
        })
    )

    return cards


def churn_by_geography(df):
    """
    Calculate customer churn rate by geography.
    """
    return (
        df.groupby("geography")["exited"]
        .mean()
        .mul(100)
        .round(2)
        .sort_values(ascending=False)
    )


def churn_by_gender(df):
    """
    Calculate customer churn rate by gender.
    """
    return (
        df.groupby("gender")["exited"]
        .mean()
        .mul(100)
        .round(2)
        .sort_values(ascending=False)
    )


def churn_by_activity(df):
    """
    Calculate customer churn rate by activity status.
    """
    churn = (
        df.groupby("is_active_member")["exited"]
        .mean()
        .mul(100)
        .round(2)
    )

    churn.index = [
        "Inactive",
        "Active"
    ]

    return churn


def average_balance_by_geography(df):
    """
    Calculate the average account balance for each geography.
    """
    return (
        df.groupby("geography")["balance"]
        .mean()
        .round(2)
        .sort_values(ascending=False)
    )


def balance_by_age_group(df):
    """
    Calculate the average account balance by age group.
    """

    age_bins = [0, 25, 35, 45, 55, 65, 100]

    age_labels = [
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-65",
        "66+"
    ]

    temp_df = df.copy()

    temp_df["age_group"] = pd.cut(
        temp_df["age"],
        bins=age_bins,
        labels=age_labels
    )

    return (
        temp_df.groupby(
            "age_group",
            observed=False
        )["balance"]
        .mean()
        .round(2)
    )


def key_metrics(df):
    """
    Return the most important business metrics.
    """
    metrics = {
        "Total Customers": len(df),
        "Average Age": round(df["age"].mean(), 2),
        "Average Credit Score": round(df["credit_score"].mean(), 2),
        "Average Balance": round(df["balance"].mean(), 2),
        "Average Salary": round(df["estimated_salary"].mean(), 2),
        "Churn Rate (%)": round(df["exited"].mean() * 100, 2)
    }

    return metrics