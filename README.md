# UPI Pulse — Transaction Intelligence & Analytics Pipeline


![Python](https://img.shields.io/badge/Python-Pandas%20%7C%20Seaborn-3776AB?style=flat-square)
![Database](https://img.shields.io/badge/PostgreSQL-Star%20Schema-336791?style=flat-square)
![BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=flat-square&logoColor=black)

## 2. Project Overview

UPI Pulse is an end-to-end transaction analytics project covering 151,668 UPI transactions from January 1, 2025 to March 29, 2025. It implements a Python ETL pipeline, a PostgreSQL star schema, SQL analytical queries, Jupyter exploratory data analysis (EDA), a 3-page Power BI dashboard, a business insights report, and a presentation deck.

Payment platforms and risk operations teams need continuous visibility into success rates, failure spikes, and fraud concentration across transaction types, ticket sizes, banks, and cities. This project converts raw transaction logs into structured, queryable tables to highlight where risk and operational failures cluster.

## 3. Business Problem

At high transaction volume, aggregate metrics such as a `97.79%` success rate or `2.06%` fraud rate can conceal high-risk corridors. Operations and fraud teams need to identify:
- Which transaction amount tiers experience elevated failure or fraud rates?
- Which transaction types (`P2P`, `P2M`, `Recharge`, `Bill Payment`) contribute the largest share of fraud?
- How do failure rates vary across time of day, banks, cities, and device types (`Android` vs. `iOS`)?

## 4. Project Objectives

- Build a repeatable Python ETL script to validate, clean, and enrich raw transaction data with time and amount-tier features.
- Model the processed dataset as a PostgreSQL star schema (`fact_transactions` + 5 dimension tables).
- Answer core performance and risk questions through SQL queries and Python EDA notebooks.
- Present interactive KPIs and segment comparisons in Power BI, accompanied by a written business insights document and slide deck.

## 5. Dataset Information

| File | Location | Verified Dimensions | Description |
| --- | --- | --- | --- |
| `Raw-UPI-Dataset-Final.csv` | `01_Raw_Data/` | 151,668 rows, 18 cols | Transaction-level UPI logs (`transaction_id`, `timestamp`, `user_upi_id`, `receiver_upi_id`, `amount`, `transaction_type`, `status`, `sender_bank`, `receiver_bank`, `device_type`, `ip_address`, `isp`, `city`, `latitude`, `longitude`, `merchant_id`, `merchant_category`, `is_fraud`) |
| `cleaned_upi_transactions.csv` | `02_Processed_Data/` | 151,668 rows, 26 cols | Cleaned dataset enriched with date/time fields, `amount_category`, and `is_merchant_transaction` |
| `fact_transaction.csv` | `02_Processed_Data/` | 151,668 rows, 17 cols | Pre-exported fact table referencing dimension surrogate keys |
| `Dim_bank.csv` | `02_Processed_Data/` | 24 rows, 2 cols | Unique bank dimension |
| `Dim_date.csv` | `02_Processed_Data/` | 88 rows, 6 cols | Date calendar (`2025-01-01` to `2025-03-29`) |
| `Dim_device.csv` | `02_Processed_Data/` | 2 rows, 2 cols | `Android` and `iOS` |
| `Dim_location.csv` | `02_Processed_Data/` | 35 rows, 4 cols | Cities with latitude/longitude |
| `Dim_transaction_type.csv` | `02_Processed_Data/` | 4 rows, 2 cols | `P2P`, `P2M`, `Recharge`, `Bill Payment` |

- **Dataset Source:** Not explicitly cited in the repository files (no external URL or license documented). Contains `151,668` records spanning ~88 days (`2025-01-01 00:01:00` to `2025-03-29 23:58:00`).
- **Data Limitations:** Covers one quarter (under 90 days), so annual seasonality cannot be measured; dataset provenance (synthetic vs. anonymized real logs) should be explicitly documented.

## 6. Technology Stack

| Category | Tools | Purpose |
| --- | --- | --- |
| Programming | Python 3, Jupyter Notebook | ETL script, database loader, profiling, exploratory analysis |
| Database | PostgreSQL (`psycopg2`) | Star schema DDL, dimension/fact loading, analytical SQL |
| Data Processing | `pandas`, `numpy` | Deduplication, timestamp parsing, feature engineering |
| Analytics | SQL (`FILTER`, window `OVER()`), Python | KPI calculation, segment failure/fraud rates, distribution profiling |
| Visualization | Power BI Desktop, `matplotlib`, `seaborn` | 3-page dashboard (`upi_pulse_dashboard.pbix`) and 8 EDA charts |
| Automation / AI | Not applicable | Not used in this project |

## 7. Project Workflow / Methodology

1. **Data Profiling (`05_EDA/01_Data_Profiling.ipynb`)**: Inspect raw CSV shape, memory usage (`123.29 MB`), column types, and newly engineered fields.
2. **ETL Pipeline (`03_ETL/etl_pipeline.py`)**: Extract raw CSV, check duplicate `transaction_id` values and critical nulls, parse timestamps (`%d-%m-%Y %H:%M`), engineer temporal features (`transaction_date`, `transaction_hour`, `day_of_week`, `is_weekend`, `month`, `year`), bucket `amount_category` (`Low` <500, `Medium` <2,000, `High` <10,000, `Very High` >=10,000), flag `is_merchant_transaction`, and export `cleaned_upi_transactions.csv`.
3. **Database Schema & Loading (`04_Database/schema.sql`, `04_Database/load_data.py`)**: Create 5 dimension tables and `fact_transactions` in PostgreSQL and load records with `ON CONFLICT DO NOTHING` dimension inserts.
4. **SQL & Python Analysis (`04_Database/analytical_queries.sql`, `05_EDA/02_Exploratory_Data_Analysis.ipynb`)**: Measure overall KPIs, transaction-type mix, amount-tier failure/fraud rates, hourly volume, city distribution, and device breakdown.
5. **Reporting & Presentation (`06_PowerBI/`, `07_Documentation/`, `08_Presentation/`)**: Build the 3-page Power BI dashboard, business insights `.docx` memo, and 11-slide `.pptx` presentation.

```mermaid
flowchart LR
    A[Raw CSV<br/>151,668 rows] --> B[ETL Pipeline<br/>etl_pipeline.py]
    B --> C[Cleaned CSV<br/>26 columns]
    C --> D[PostgreSQL Star Schema<br/>5 Dims + Fact]
    D --> E[SQL Queries<br/>analytical_queries.sql]
    C --> F[Python EDA<br/>8 Figures]
    D --> G[Power BI Dashboard<br/>3 Pages]
```

## 8. Data Analysis and Technical Implementation

- **ETL Feature Engineering (`03_ETL/etl_pipeline.py`):** Uses strict `pd.to_datetime(..., format='%d-%m-%Y %H:%M', errors='coerce')`, deduplicates on `transaction_id`, flags merchant payments via `merchant_id.notna()`, and prints a post-run data quality summary (row count, date range, success rate, fraud rate, merchant share).
- **Star Schema (`04_Database/schema.sql`):**
  - Dimensions: `dim_bank` (24 banks), `dim_date` (88 dates), `dim_location` (35 cities), `dim_device` (2 devices), `dim_transaction_type` (4 types).
  - Fact: `fact_transactions` keyed on `transaction_id` with foreign keys for both `sender_bank_id` and `receiver_bank_id` (role-playing bank dimension).
- **Analytical SQL (`04_Database/analytical_queries.sql`):** Uses PostgreSQL `COUNT(*) FILTER (WHERE ...)` and window share calculations (`SUM(COUNT(*)) OVER()`) for KPI rollups, transaction-type shares, amount-tier risk, hourly failure trends, and weekday/weekend breakdowns.
- **Python EDA (`05_EDA/02_Exploratory_Data_Analysis.ipynb`):** Generates 8 distribution and segment charts saved in `05_EDA/figures/` (`output.png` through `output7.png`).

## 9. Key Findings and Insights

All values below are independently verified directly from `02_Processed_Data/cleaned_upi_transactions.csv` and cross-checked against `05_EDA/02_Exploratory_Data_Analysis.ipynb` and `07_Documentation/UPI_Pulse_Business_Insights.docx`.

| Overall Metric | Verified Value |
| --- | ---: |
| Total Transactions | 151,668 |
| Successful / Failed | 148,313 (97.79%) / 3,355 (2.21%) |
| Flagged Fraud Transactions | 3,131 (2.06%) |
| Total Transaction Value | ₹62.52 Crore |
| Average / Median Amount | ₹4,122.06 / ₹1,769.87 (min ₹1.67, max ₹99,935.35) |

### Risk by Amount Category

| Amount Category | Transactions | Share of Volume | Failure Rate | Fraud Rate |
| --- | ---: | ---: | ---: | ---: |
| Low (< ₹500) | 21,273 | 14.03% | 1.85% | 2.10% |
| Medium (₹500 – ₹1,999) | 64,213 | 42.34% | 1.99% | 0.89% |
| High (₹2,000 – ₹9,999) | 57,592 | 37.97% | 2.14% | 1.63% |
| Very High (>= ₹10,000) | 8,590 | 5.66% | 5.31% | 13.62% |

- **Very High value transactions carry the sharpest risk concentration:** Just `5.66%` of volume (`8,590` transactions) exhibits a `13.62%` fraud rate (over 6x the `2.06%` overall rate) and a `5.31%` failure rate.
- **Fraud rate by transaction type (verified from CSV):** `P2P` (`91,557` txns, `60.37%` of volume, `2.39%` failure, `2.80%` fraud) leads `P2M` (`30,208` txns, `19.92%`, `1.89%` failure, `0.99%` fraud), `Recharge` (`14,908` txns, `9.83%`, `2.01%` failure, `0.92%` fraud), and `Bill Payment` (`14,995` txns, `9.89%`, `1.99%` failure, `0.87%` fraud).
- **Device parity:** Fraud rates are nearly identical across `Android` (`2.08%`) and `iOS` (`2.04%`).

## 10. Dashboard / Application Preview

The interactive Power BI report (`06_PowerBI/upi_pulse_dashboard.pbix`) contains 3 pages (`Overview`, `Risk Analysis`, `Bank & City Performance`), though **no Power BI dashboard screenshots are currently committed** to the repository.

Below are the existing Python EDA plots exported in `05_EDA/figures/`:

![EDA Chart 1](05_EDA/figures/output.png)
![EDA Chart 2](05_EDA/figures/output1.png)
![EDA Chart 3](05_EDA/figures/output2.png)
![EDA Chart 4](05_EDA/figures/output3.png)
![EDA Chart 5](05_EDA/figures/output4.png)
![EDA Chart 6](05_EDA/figures/output5.png)
![EDA Chart 7](05_EDA/figures/output6.png)
![EDA Chart 8](05_EDA/figures/output7.png)

### Data-Grounded Visual Summary

> *Visual summary generated directly from this repository's verified source files.*

![UPI Pulse Risk & Volume Dashboard Overview](docs/images/upi_pulse_risk_dashboard.svg)

### Key Deliverables & Quick Links

| Deliverable | File |
| --- | --- |
| Power BI Dashboard | [`06_PowerBI/upi_pulse_dashboard.pbix`](06_PowerBI/upi_pulse_dashboard.pbix) |
| Business Insights Report | [`07_Documentation/UPI_Pulse_Business_Insights.docx`](07_Documentation/UPI_Pulse_Business_Insights.docx) |
| Presentation Deck (11 Slides) | [`08_Presentation/UPI_Pulse_Project_Presentation.pptx`](08_Presentation/UPI_Pulse_Project_Presentation.pptx) |
| ETL Pipeline | [`03_ETL/etl_pipeline.py`](03_ETL/etl_pipeline.py) |
| PostgreSQL Star Schema & Queries | [`04_Database/schema.sql`](04_Database/schema.sql) · [`04_Database/load_data.py`](04_Database/load_data.py) · [`04_Database/analytical_queries.sql`](04_Database/analytical_queries.sql) |
| EDA Notebooks | [`05_EDA/01_Data_Profiling.ipynb`](05_EDA/01_Data_Profiling.ipynb) · [`05_EDA/02_Exploratory_Data_Analysis.ipynb`](05_EDA/02_Exploratory_Data_Analysis.ipynb) |

## 11. Business Recommendations / Practical Applications

Based on the verified risk concentrations above (proposed controls, not tested interventions):

1. **Apply step-up controls to Very High-value transfers (>= ₹10,000):** Introduce additional authentication or real-time fraud scoring where fraud rate reaches `13.62%` and failure rate reaches `5.31%`.
2. **Prioritize monitoring on P2P transactions:** Because P2P combines the highest fraud rate (`2.80%`) with the largest share of volume, velocity checks and payee risk scoring offer the highest coverage.
3. **Investigate high-failure segments and banks:** Use the PostgreSQL star schema and Power BI bank/city page to monitor technical failures by sender/receiver bank and hour of day.
4. **Use Medium-value transactions as a baseline:** Contrast anomaly patterns against the lowest-fraud amount tier (`0.89%`).

## 12. Project Structure

```text
UPI_Pluse/
├── 01_Raw_Data/
│   └── Raw-UPI-Dataset-Final.csv
├── 02_Processed_Data/
│   ├── Dim_bank.csv
│   ├── Dim_date.csv
│   ├── Dim_device.csv
│   ├── Dim_location.csv
│   ├── Dim_transaction_type.csv
│   ├── cleaned_upi_transactions.csv
│   └── fact_transaction.csv
├── 03_ETL/
│   └── etl_pipeline.py
├── 04_Database/
│   ├── schema.sql
│   ├── load_data.py
│   └── analytical_queries.sql
├── 05_EDA/
│   ├── 01_Data_Profiling.ipynb
│   ├── 02_Exploratory_Data_Analysis.ipynb
│   └── figures/                    # output.png to output7.png
├── 06_PowerBI/
│   └── upi_pulse_dashboard.pbix
├── 07_Documentation/
│   ├── README (1).md               # Duplicate copy of original README.md
│   └── UPI_Pulse_Business_Insights.docx
├── 08_Presentation/
│   └── UPI_Pulse_Project_Presentation.pptx
└── README.md
```

## 13. How to Run the Project

### Prerequisites
- Python 3.x with `pandas`, `numpy`, `psycopg2`, `matplotlib`, `seaborn`, and Jupyter
- PostgreSQL (local database named `upi_pulse`)
- Power BI Desktop

### Setup & Execution
1. Clone the repository and create a Python environment with the libraries listed above (no `requirements.txt` is currently committed).
2. Run the ETL pipeline from inside `03_ETL/` (paths in the script use `../`):
   ```bash
   cd 03_ETL
   python etl_pipeline.py
   ```
3. Create the PostgreSQL database `upi_pulse`, then execute `04_Database/schema.sql`.
4. Configure your local PostgreSQL password in `04_Database/load_data.py` (or refactor to read from environment variables) and run:
   ```bash
   cd 04_Database
   python load_data.py
   ```
5. Execute `04_Database/analytical_queries.sql` in `psql` or pgAdmin.
6. Run `05_EDA/01_Data_Profiling.ipynb` and `05_EDA/02_Exploratory_Data_Analysis.ipynb` to reproduce profiling checks and charts.
7. Open `06_PowerBI/upi_pulse_dashboard.pbix` in Power BI Desktop and refresh data paths to either PostgreSQL or `02_Processed_Data/*.csv`.

## 14. Challenges and Key Design Decisions

- **Role-playing bank dimension:** Modeling both `sender_bank_id` and `receiver_bank_id` against a single `dim_bank` table avoids duplicating bank metadata while preserving directional payment analysis.
- **Explicit amount bucketing:** Fixed INR thresholds (`500`, `2,000`, `10,000`) make risk comparisons interpretable across SQL, Python, and Power BI.
- **Relative paths requiring directory context:** `etl_pipeline.py` uses `../01_Raw_Data/...` relative paths, so scripts must be run from their subdirectories rather than repository root.
- **Credential handling in loader:** `04_Database/load_data.py` stores a local `DB_CONFIG` dictionary rather than reading environment variables via `.env`; switching to `os.getenv` is recommended.

## 15. Limitations and Future Improvements

### Current Limitations
- No dataset source URL, license, or synthetic-vs-real disclosure in the repository.
- No `requirements.txt` or `.env.example` committed.
- No screenshots exported for the 3-page Power BI dashboard (`06_PowerBI/`).
- Minor file hygiene issues: repository name typo (`UPI_Pluse` instead of `UPI_Pulse`), duplicate `07_Documentation/README (1).md`, generic figure filenames (`output.png`–`output7.png`), and `01_Data_Profiling.ipynb` showing a 25-column snapshot while the saved CSV and EDA notebook show 26 columns (after `year` was added).
- Large raw/processed CSVs (~88 MB combined) are tracked directly in Git.

### Future Improvements
- Export and embed screenshots for all 3 Power BI dashboard pages and rename EDA plots descriptively.
- Add `requirements.txt`, `.env.example`, and dataset provenance notes.
- Refactor `04_Database/load_data.py` to read database credentials from environment variables.
- Remove duplicate `07_Documentation/README (1).md` and consider renaming the repository to `UPI_Pulse`.

## 16. Skills Demonstrated

- Python ETL pipeline design, validation, and feature engineering
- Star schema dimensional modeling (role-playing bank dimension) in PostgreSQL
- Database loading with `psycopg2` and conflict-safe dimension inserts
- Analytical SQL (`FILTER`, window percentages, temporal and segment rollups)
- Exploratory data analysis and visualization (`matplotlib`, `seaborn`)
- Power BI reporting and business storytelling (`.docx` memo and `.pptx` deck)

## 17. Author

**Sai Divyashree.B**  
GitHub: [https://github.com/saiworks0311](https://github.com/saiworks0311)
