CREATE DATABASE IF NOT EXISTS sales;
USE sales;

CREATE TABLE IF NOT EXISTS sales_data (
  product_id  INT NOT NULL,
  customer_id INT NOT NULL,
  price       INT NOT NULL,
  quantity    INT NOT NULL,
  timestamp   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
