USE sales;

-- After importing oltpdata.csv (expect 2603 rows)
SELECT COUNT(*) FROM sales_data;

-- Index on timestamp to speed up incremental extracts
CREATE INDEX ts ON sales_data (timestamp);
SHOW INDEX FROM sales_data;
