"""
utils.py

General helper functions and project paths.
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "banking_data.csv"

PROCESSED_DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "cleaned_banking_data.csv"
)

FIGURES_PATH = PROJECT_ROOT / "figures"


def create_project_directories():
    """
    Create required directories.
    """

    FIGURES_PATH.mkdir(
        parents=True,
        exist_ok=True
    )


def print_header(title):
    """
    Print formatted section headers.
    """

    print("=" * 60)
    print(title)
    print("=" * 60)


def separator():
    """
    Print separator line.
    """

    print("-" * 60)