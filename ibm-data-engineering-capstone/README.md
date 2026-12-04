# IBM Data Engineering Capstone Project

End-to-end data platform for an e-commerce company: transactional data in MySQL, catalog data in MongoDB, a PostgreSQL staging/production warehouse, ETL with Python and Airflow, BI dashboards in Cognos Analytics, and big data analytics with Spark.

Built as the capstone of the **IBM Data Engineering Professional Certificate** (Coursera).

## Architecture

![Data Platform Architecture](images/data_platform_architecture.png)

| Layer | Technology | Purpose |
|---|---|---|
| OLTP | MySQL | Transactional sales data |
| NoSQL | MongoDB | Product catalog |
| Staging warehouse | PostgreSQL | Staging and star schema |
| Production warehouse | IBM Db2 | Production analytics |
| ETL | Python, Bash, Apache Airflow | Incremental sync and log processing |
| BI | IBM Cognos Analytics | Dashboards |
| Big data | Apache Spark | Search-term analytics, sales forecasting |

## Acknowledgements
Datasets and lab environment provided by IBM / Coursera for the IBM Data Engineering Professional Certificate.
