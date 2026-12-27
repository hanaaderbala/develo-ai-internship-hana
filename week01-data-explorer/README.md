# Week 01 – Data Explorer

## Overview

A Python command-line tool that explores CSV datasets,
calculates descriptive statistics, and automatically
generates data visualization charts.

## Features

- Row count
- Missing value detection
- Column data types
- Summary statistics
- Distribution histogram
- Correlation heatmap
- Average values bar chart
- Command-line interface

## Dataset

Students Performance in Exams from Kaggle.

Source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

The dataset contains 1,000 student records and 8 columns.

## How to Run

### Option 1: Quick Start with Sample Data

A small synthetic sample dataset (`sample.csv`) is included
in the repository for quick testing without downloading
the original dataset.

From the repository root, run:

```bash
cd week01-data-explorer
uv sync
uv run explore sample.csv
```

### Option 2: Run with the Full Dataset

Download the dataset from Kaggle, extract the CSV file,
and save it as `data.csv` inside `week01-data-explorer`.

From the repository root, run:

```bash
cd week01-data-explorer
uv sync
uv run explore data.csv
```

The generated charts are saved in the `outputs/` folder.

## Results

- Total records: 1,000
- Total columns: 8
- Numerical columns: 3
- Missing values: 0
- Average math score: 66.09
- Average reading score: 69.17
- Average writing score: 68.05

Reading has the highest average score.

## Testing and Code Quality

Run the following commands from the repository root:

```bash
uv run pytest -v
uv run ruff check .
```

All five automated tests passed locally.
Ruff reported no remaining errors.

## Technologies

- Python 3.12
- Pandas
- Matplotlib
- Seaborn
- Argparse
- Pytest
- Ruff
- uv
- Git and GitHub

## Future Improvements

- Allow users to select columns for visualization.
- Improve error handling for invalid CSV files.
- Support additional chart types.
- Generate automated data analysis reports.
