import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def load_data(file):
    return pd.read_csv(file)


def analyze_data(df):
    return {
        "row_count": len(df),
        "missing_values": df.isnull().sum(),
        "column_types": df.dtypes,
        "summary": df.describe(),
    }


def generate_charts(df, output_dir="outputs"):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        print("No numerical data available for charts.")
        return

    # Chart 1: Distribution
    column = numeric_df.columns[0]

    plt.figure(figsize=(8, 5))
    sns.histplot(numeric_df[column], bins=20, kde=True)
    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output_dir / "distribution.png")
    plt.close()

    # Chart 2: Correlation heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        vmin=-1,
        vmax=1,
    )
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(output_dir / "correlation.png")
    plt.close()

    # Chart 3: Average values
    plt.figure(figsize=(8, 5))
    numeric_df.mean().plot(kind="bar", color="skyblue")
    plt.title("Average Values by Column")
    plt.ylabel("Average Value")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output_dir / "average_scores.png")
    plt.close()

    print(f"\nThree charts saved to {output_dir}")


def main():
    parser = argparse.ArgumentParser(
        description="Explore a CSV dataset and generate charts."
    )
    parser.add_argument("file", help="Path to the CSV file")
    args = parser.parse_args()

    df = load_data(args.file)
    results = analyze_data(df)

    print("=== DATA EXPLORER ===")

    print("\nRow count:")
    print(results["row_count"])

    print("\nMissing values:")
    print(results["missing_values"])

    print("\nColumn types:")
    print(results["column_types"])

    print("\nSummary statistics:")
    print(results["summary"])

    generate_charts(df)


if __name__ == "__main__":
    main()