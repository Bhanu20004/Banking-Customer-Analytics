"""
main.py

Entry point for the Banking Customer Analytics project.
"""

from src.cleaning import (
    load_data,
    clean_dataset,
    save_dataset
)
from src.analysis import (
    key_metrics
)
from src.utils import (
    RAW_DATA_PATH,
    PROCESSED_DATA_PATH,
    print_header
)


def main():
    print_header("BANKING CUSTOMER ANALYTICS")

    # Load data
    df = load_data(RAW_DATA_PATH)

    # Clean data
    df = clean_dataset(df)

    # Save cleaned dataset
    save_dataset(df, PROCESSED_DATA_PATH)

    # Display key metrics
    metrics = key_metrics(df)

    print("\nKey Metrics\n")

    for metric, value in metrics.items():
        print(f"{metric}: {value}")

    print("\nProject executed successfully.")


if __name__ == "__main__":
    main()