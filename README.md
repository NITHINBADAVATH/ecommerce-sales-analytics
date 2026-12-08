# E-commerce Sales Analytics & ETL Pipeline

A reproducible data engineering and analytics portfolio project built using Python, Pandas, SQLite, SQL and Matplotlib.

**Dataset:** fully synthetic, generated with seed 42 for calendar year 2025. No actual company, customer or transaction data is used. The metrics below illustrate the pipeline, not real market findings.

## Project objectives

- Build a repeatable extract, transform and load (ETL) workflow.
- Detect duplicate orders, missing fields and invalid values; retain rejected records for auditing.
- Use SQL aggregations, CTEs and window functions to analyse sales, regional performance, returns and repeat customers.
- Generate a business KPI dashboard and automated data quality checks.

## Architecture

```mermaid
flowchart LR
    A[Synthetic CSV] --> B[Python and Pandas validation]
    B --> C[Clean orders and derived values]
    B --> D[Rejected rows and quality report]
    C --> E[SQLite orders table]
    E --> F[SQL KPI reports]
    F --> G[Matplotlib dashboard]
```

## Example results

| Metric | Value |
|---|---:|
| Raw records | 12,060 |
| Duplicate rows removed | 60 |
| Invalid rows removed | 90 |
| Valid orders | 11,910 |
| Delivered orders | 10,199 |
| Delivered net revenue | INR 44,684,105.49 |
| Average delivered order value | INR 4,381.22 |
| Return rate | 5.00% |
| Cancellation rate | 9.36% |

In the simulated dataset, Electronics contributes the most revenue (INR 24.09 million), Central is the highest-revenue region (INR 9.37 million), and 2,270 customers have multiple delivered orders. These results reflect the simulated distribution, not actual customer behaviour.

## Quick start

Requires Python 3.11 or a compatible modern version.

```bash
python -m venv .venv
```

Activate on Windows PowerShell: `.venv\Scripts\Activate.ps1`  
Activate on macOS/Linux: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python run.py
python -m unittest discover -s tests -v
```

The pipeline regenerates the input CSV, runs the ETL process, executes five SQL reports and builds the dashboard at `outputs/dashboard.png`. Four tests check row reconciliation, schema validation, record validity and revenue. A GitHub Actions workflow runs the tests and pipeline on pushes and pull requests when enabled.

## Repository structure

- `src/generate_data.py`: reproducible synthetic source data
- `src/pipeline.py`: ETL, validations, SQLite loading, reports
- `src/visualize.py`: dashboard generation
- `sql/`: five SQL reports, including monthly growth and category ranks
- `outputs/`: example KPI and quality reports
- `tests/test_pipeline.py`: four automated tests
- `.github/workflows/ci.yml`: CI workflow
- `run.py`: pipeline entry point

The raw and clean datasets, rejected records, SQLite database and dashboard image are generated locally by running the pipeline rather than stored in the repository.

## Data dictionary

Each row represents a single order (not a multi-line order).

| Field | Description |
|---|---|
| order_id | Unique synthetic identifier |
| order_date | ISO-format date |
| customer_id | Synthetic customer identifier |
| region, category | Geographic region and product category |
| quantity, unit_price | Units purchased and price per unit in INR |
| discount_pct | Percentage discount between 0 and 100 |
| status | Delivered, Cancelled or Returned |
| gross_value | Quantity multiplied by unit price |
| net_value | Gross value less discount |
| revenue | Net value for delivered orders; zero otherwise |

## Data quality and KPI definitions

Required columns and text fields are validated. Duplicate order identifiers retain the first occurrence. Invalid dates, missing fields, nonpositive prices, nonpositive or fractional quantities, unsupported statuses and invalid discounts are rejected. Each rejected row carries a reason. Raw count equals valid plus rejected count. Production handling of conflicting duplicate orders would require an explicit policy.

Revenue counts delivered orders only. Average order value uses delivered orders only. Return and cancellation rates use all valid orders as the denominator. Repeat customers have at least two delivered orders within the observation period. Taxes, shipping, partial refunds and accounting profit are not modeled.

## Future improvements

- PySpark and Spark SQL for distributed processing.
- Incremental ingestion, Parquet storage and dimensional data modeling.
- Apache Airflow orchestration and cloud deployment.

These are planned extensions, not implemented features.
