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

## Project structure

```
01-oltp-mysql/        OLTP schema, sample data, queries, backup script
02-nosql-mongodb/     Catalog import, indexes, queries, export
03-data-warehouse/    Star schema and OLAP queries
04-bi-dashboard/      Cognos dashboard
05-etl-pipelines/     Incremental sync script and Airflow DAG
06-spark-analytics/   Spark analysis and sales forecast
```

## 1. OLTP database (MySQL)
Created the `sales` database and `sales_data` table, imported `oltpdata.csv` (2,603 rows), indexed `timestamp`, and automated backups with `datadump.sh`.

![Row count](images/01_row_count.png)
![Index](images/01_index.png)
![Dump](images/01_dump.png)

## 2. NoSQL catalog (MongoDB)
Imported the catalog, indexed `type`, ran counts and averages, and exported smart phone data to CSV. See [commands](02-nosql-mongodb/commands.md).

![Queries](images/02_queries.png)

## 3. Data warehouse
Designed a star schema (`DimDate`, `DimCategory`, `DimCountry`, `FactSales`) and wrote OLAP queries using `GROUPING SETS`, `ROLLUP`, `CUBE` and a materialized view. See [schema](03-data-warehouse/schema.sql) and [queries](03-data-warehouse/queries.sql).

![ERD](images/03_erd.png)
![Rollup](images/03_rollup.png)

## 4. BI dashboard
See [04-bi-dashboard](04-bi-dashboard/README.md).

![Dashboard](images/04_dashboard.png)

## 5. ETL and pipelines
- [`sync_data.py`](05-etl-pipelines/sync_data.py): incremental MySQL to PostgreSQL sync
- [`process_web_log.py`](05-etl-pipelines/process_web_log.py): Airflow DAG (extract, transform, load)

![Sync output](images/05_sync.png)
![Airflow DAG](images/05_dag.png)

## 6. Big data analytics (Spark)
- [`searchterms_analysis.py`](06-spark-analytics/searchterms_analysis.py)
- [`sales_forecast.py`](06-spark-analytics/sales_forecast.py)

![Spark output](images/06_spark.png)

## How to reproduce
1. Run each lab in an environment with MySQL, MongoDB, PostgreSQL, Airflow and Spark (I used IBM Skills Network Labs).
2. Follow the folders in order.
3. Set credentials as environment variables (see `sync_data.py`). Never commit them.

## What I learned
- Designing OLTP, NoSQL and star-schema models
- Incremental ETL and workflow orchestration with Airflow
- OLAP queries and BI dashboarding
- Distributed analytics and ML inference with Spark

## Acknowledgements
Datasets and lab environment provided by IBM / Coursera for the IBM Data Engineering Professional Certificate.
