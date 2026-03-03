# Data Analyst Project: Retail Sales Analysis

This project is a compact, portfolio-friendly **data analyst project** that demonstrates:

- Data loading and cleaning
- KPI calculation
- Regional performance analysis
- Product ranking by revenue
- Output generation for reporting

## Project Structure

```text
.
├── analysis.py
├── data/
│   └── sales_data.csv
├── outputs/
│   ├── analysis_report.md
│   └── sales_summary_by_region.csv
└── README.md
```

## Dataset

The sample dataset (`data/sales_data.csv`) contains transactional sales data with:

- Order/date info
- Region and channel
- Product/category
- Units, unit price, and discount percentage

## How to Run

From the project root:

```bash
python3 analysis.py
```

This generates:

- `outputs/sales_summary_by_region.csv`
- `outputs/analysis_report.md`

## Example Analyst Questions Answered

1. What is the total net revenue and average order value?
2. Which region performs best/worst by revenue?
3. Which products generate the most revenue?
4. What actions can improve business outcomes?

## Next Improvements (optional)

- Add a Jupyter notebook with visualizations
- Expand to monthly trend analysis
- Build an interactive dashboard (Power BI/Tableau/Streamlit)
