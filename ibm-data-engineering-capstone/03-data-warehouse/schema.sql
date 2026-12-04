-- Star schema for the sales data warehouse (PostgreSQL)
CREATE TABLE IF NOT EXISTS dimdate (
  dateid      INT PRIMARY KEY,
  date        DATE NOT NULL,
  year        INT NOT NULL,
  quarter     INT NOT NULL,
  quartername VARCHAR(2) NOT NULL,
  month       INT NOT NULL,
  monthname   VARCHAR(20) NOT NULL,
  day         INT NOT NULL,
  weekday     INT NOT NULL,
  weekdayname VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS dimcategory (
  categoryid INT PRIMARY KEY,
  category   VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS dimcountry (
  countryid INT PRIMARY KEY,
  country   VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS factsales (
  salesid    INT PRIMARY KEY,
  dateid     INT NOT NULL REFERENCES dimdate(dateid),
  countryid  INT NOT NULL REFERENCES dimcountry(countryid),
  categoryid INT NOT NULL REFERENCES dimcategory(categoryid),
  amount     INT NOT NULL
);
