# UPI Pulse – End-to-End Transaction Intelligence & Analytics Pipeline

![Project Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Domain](https://img.shields.io/badge/Domain-FinTech%20%7C%20UPI-blue)
![Tools](https://img.shields.io/badge/Tools-Python%20%7C%20SQL%20%7C%20Power%20BI%20%7C%20PostgreSQL-orange)

---

### Project Overview

**UPI Pulse** is a complete end-to-end Data Analytics project focused on India’s Unified Payments Interface (UPI) ecosystem.  

The project takes raw UPI-style transaction data and walks through the full analytics lifecycle:

**Raw Data → ETL Pipeline → PostgreSQL Data Warehouse → SQL Analysis → Python EDA → Power BI Dashboard → Business Recommendations**

This project is designed to demonstrate the practical skills expected from a fresher Data Analyst.

---

### Business Problem

Digital payments in India have grown rapidly through UPI. With high transaction volumes, it becomes critical to:

- Monitor success and failure rates
- Detect fraud patterns early
- Understand user behavior across banks, cities, devices, and transaction types
- Provide actionable insights to reduce risk and improve performance

This project aims to answer key business questions around transaction health, failure drivers, and fraud risk.

---

### Dataset

- **Records**: 151,668 transactions  
- **Time Period**: January 2025 – March 2025  
- **Key Fields**: Transaction amount, status, type (P2P/P2M/Bill Payment/Recharge), sender & receiver bank, device type, city, merchant category, fraud flag, and timestamp  

> Note: The dataset is synthetic and created for portfolio/educational purposes.

---

### Project Architecture

```text
01_Raw_Data/
02_Processed_Data/
03_ETL/
04_Database/          ← PostgreSQL Star Schema
05_EDA/               ← Python Exploratory Analysis
06_PowerBI/           ← Interactive Dashboard
07_Documentation/
```

**Data Model (Star Schema)**
- Fact Table: `fact_transactions`
- Dimension Tables: `dim_bank`, `dim_date`, `dim_location`, `dim_device`, `dim_transaction_type`

---

### Tech Stack

| Category              | Tools                          |
|-----------------------|--------------------------------|
| Data Processing       | Python (Pandas)                |
| Database              | PostgreSQL                     |
| Querying              | SQL                            |
| Exploratory Analysis  | Python (Pandas, Matplotlib, Seaborn) |
| Visualization         | Power BI                       |
| Version Control       | Git & GitHub                   |

---

### Key Insights

| Insight                              | Finding                              |
|--------------------------------------|--------------------------------------|
| Overall Success Rate                 | **97.79%**                           |
| Overall Fraud Rate                   | **2.06%**                            |
| Highest Risk Segment                 | Very High amount transactions → **13.62% fraud rate** |
| Most Fraud-Prone Type                | P2P (2.80% fraud rate)               |
| Safest Amount Category               | Medium (0.89% fraud rate)            |
| Top Cities by Volume                 | Delhi > Mumbai > Kolkata             |

---

### Business Recommendations

1. **Strengthen controls on Very High value transactions**  
   Introduce step-up authentication and real-time fraud scoring for high-value transfers.

2. **Focus fraud prevention efforts on P2P corridor**  
   P2P contributes the majority of fraud cases. Apply velocity checks and beneficiary risk profiling.

3. **Monitor and engage high-failure banks**  
   Work with banks showing elevated failure rates to improve technical reliability.

4. **Use Medium-value behavior as risk baseline**  
   Design anomaly detection rules using the safest segment as the reference point.

---

### Power BI Dashboard

The interactive dashboard contains 3 pages:

1. **Overview** – High-level KPIs, transaction mix, and daily trends  
2. **Risk Analysis** – Failure & Fraud deep dive by amount category and transaction type  
3. **Bank & City Performance** – Comparative performance across banks and cities  

---

### How to Reproduce This Project

1. Clone the repository
2. Place the raw dataset in `01_Raw_Data/`
3. Run the ETL script in `03_ETL/`
4. Create the PostgreSQL database and load data using scripts in `04_Database/`
5. Perform EDA using the notebook in `05_EDA/`
6. Connect Power BI to the database (or use the provided CSVs) and open the dashboard

---

### Skills Demonstrated

- End-to-end ETL pipeline development
- Data cleaning & feature engineering
- Star schema design in PostgreSQL
- Advanced SQL analysis
- Python EDA & visualization
- Interactive dashboarding in Power BI
- Translating data insights into business recommendations
- Structured project documentation

---

### Author

**Sai Divyashree**  
Aspiring Data Analyst  

---

### License

This project is intended for portfolio and educational use.
