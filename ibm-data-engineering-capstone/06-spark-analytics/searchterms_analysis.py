"""Analyse search term data with Spark DataFrames."""
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SearchTerms").getOrCreate()

df = spark.read.csv("searchterms.csv", header=True, inferSchema=True)

print("Rows:", df.count(), "Columns:", len(df.columns))
df.show(5)

df.createOrReplaceTempView("searchterms")

print("Number of times 'gaming laptop' was searched:")
spark.sql("SELECT COUNT(*) FROM searchterms WHERE searchterm = 'gaming laptop'").show()

print("Top 5 most frequent search terms:")
spark.sql("""SELECT searchterm, COUNT(*) AS cnt
             FROM searchterms GROUP BY searchterm
             ORDER BY cnt DESC LIMIT 5""").show()
