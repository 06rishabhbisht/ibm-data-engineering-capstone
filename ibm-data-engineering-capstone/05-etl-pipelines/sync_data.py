"""Incrementally sync new rows from the MySQL OLTP DB to the PostgreSQL staging warehouse.

Credentials come from environment variables, never hard-coded:
  MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, PG_HOST, PG_USER, PG_PASSWORD
"""
import os
import mysql.connector
import psycopg2

mysql_conn = mysql.connector.connect(
    host=os.environ["MYSQL_HOST"], user=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"], database="sales")
pg_conn = psycopg2.connect(
    host=os.environ["PG_HOST"], user=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"], dbname="postgres")


def get_last_rowid():
    """Latest rowid already present in the warehouse."""
    cur = pg_conn.cursor()
    cur.execute("SELECT COALESCE(MAX(rowid), 0) FROM sales_data")
    return cur.fetchone()[0]


def get_latest_records(rowid):
    """All MySQL records newer than rowid."""
    cur = mysql_conn.cursor()
    cur.execute("SELECT rowid, product_id, customer_id, quantity FROM sales_data WHERE rowid > %s", (rowid,))
    return cur.fetchall()


def insert_records(records):
    cur = pg_conn.cursor()
    cur.executemany(
        "INSERT INTO sales_data (rowid, product_id, customer_id, quantity) VALUES (%s, %s, %s, %s)",
        records)
    pg_conn.commit()


if __name__ == "__main__":
    last = get_last_rowid()
    print("Last row id on production datawarehouse =", last)
    new = get_latest_records(last)
    print("New rows on staging datawarehouse =", len(new))
    insert_records(new)
    print("New rows inserted into production datawarehouse =", len(new))
    mysql_conn.close()
    pg_conn.close()
