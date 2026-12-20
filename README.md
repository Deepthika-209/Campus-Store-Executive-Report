# Campus Store – Executive Sales Analysis Report

## Project Overview

This project performs exploratory sales analysis for a fictional campus store using Python, pandas and Matplotlib.

It examines category revenue, daily revenue, order revenue distribution and regional order values.

## Technologies Used

- Python
- Pandas
- Matplotlib

## Project Structure

```text
Campus-Store-Executive-Report/
├── data/
│   └── campus_store_sales.csv
├── charts/
│   ├── category_revenue.png
│   ├── daily_revenue.png
│   ├── order_revenue_distribution.png
│   └── regional_order_values.png
├── outputs/
│   ├── data_profile.txt
│   ├── regional_summary.csv
│   ├── category_revenue.csv
│   └── daily_revenue.csv
├── analyze_sales.py
├── report.md
├── README.md
└── requirements.txt
```

## Dataset

The synthetic dataset contains 40 sales transactions across:

- Three product categories.
- Two regions.
- Ten dates.
- Unique order IDs.
- Quantity and unit price information.

Each row represents one sales transaction.

## Prerequisites

- Python 3.10 or later.
- Internet connection for initial package installation.

## Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## Execution

Run the analysis script from the project root directory:

```bash
python analyze_sales.py
```

The script profiles the dataset, calculates regional summaries, generates four charts and saves supporting CSV outputs.

## Generated Outputs

- `outputs/data_profile.txt`: Dataset quality and profiling results.
- `outputs/regional_summary.csv`: Regional performance metrics.
- `outputs/category_revenue.csv`: Revenue by category.
- `outputs/daily_revenue.csv`: Revenue by date.
- `charts/`: Four generated sales visualizations.
- `report.md`: Executive analysis and findings.

## Key Results

- Total revenue: ₹6,905.
- Total transactions: 40.
- Highest-revenue category: Art Supplies.
- Highest-revenue region: North.
- Regional and chart revenue reconciliation checks passed.

## Limitations

- The dataset is synthetic.
- The analysis covers only ten dates.
- The observed patterns do not establish causes or predict future sales.
- Recommendations should be validated with actual store records.

## Author

Campus Store Executive Sales Analysis – Mini-Lab Project.