-- Grouping sets: total sales by country, by category, and overall
SELECT country, category, SUM(amount) AS totalsales
FROM factsales f
JOIN dimcountry  c ON f.countryid  = c.countryid
JOIN dimcategory k ON f.categoryid = k.categoryid
GROUP BY GROUPING SETS (country, category, ());

-- Rollup: total sales by year and country
SELECT d.year, c.country, SUM(f.amount) AS totalsales
FROM factsales f
JOIN dimdate    d ON f.dateid    = d.dateid
JOIN dimcountry c ON f.countryid = c.countryid
GROUP BY ROLLUP (d.year, c.country)
ORDER BY d.year, c.country;

-- Cube: average sales by year and country
SELECT d.year, c.country, AVG(f.amount) AS averagesales
FROM factsales f
JOIN dimdate    d ON f.dateid    = d.dateid
JOIN dimcountry c ON f.countryid = c.countryid
GROUP BY CUBE (d.year, c.country);

-- Materialized view: total sales per country
CREATE MATERIALIZED VIEW total_sales_per_country AS
SELECT c.country, SUM(f.amount) AS total_sales
FROM factsales f
JOIN dimcountry c ON f.countryid = c.countryid
GROUP BY c.country;

REFRESH MATERIALIZED VIEW total_sales_per_country;
SELECT * FROM total_sales_per_country;
