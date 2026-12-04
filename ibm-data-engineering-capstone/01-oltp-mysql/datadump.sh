#!/bin/bash
# Exports the sales_data table from MySQL to a SQL dump file.
mysqldump -u root -p sales sales_data > sales_data.sql
