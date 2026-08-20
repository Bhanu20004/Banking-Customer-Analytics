"""
visualization.py

Reusable visualization functions for the
Banking Customer Analytics project.
"""

import matplotlib.pyplot as plt


plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.size"] = 12
plt.rcParams["axes.titlesize"] = 16
plt.rcParams["axes.labelsize"] = 12


def save_bar_chart(data, title, xlabel, ylabel, output_path):
    """
    Save a bar chart.
    """

    plt.figure()

    plt.bar(
        data.index.astype(str),
        data.values
    )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def save_histogram(data, bins, title, xlabel, ylabel, output_path):
    """
    Save a histogram.
    """

    plt.figure()

    plt.hist(
        data,
        bins=bins
    )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def save_pie_chart(data, title, output_path):
    """
    Save a pie chart.
    """

    plt.figure()

    plt.pie(
        data.values,
        labels=data.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title(title)

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def save_horizontal_bar_chart(
    data,
    title,
    xlabel,
    ylabel,
    output_path
):
    """
    Save a horizontal bar chart.
    """

    plt.figure()

    plt.barh(
        data.index.astype(str),
        data.values
    )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.tight_layout()

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()