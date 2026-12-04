"""Load the pre-trained sales forecasting model and predict 2023 sales."""
from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegressionModel

spark = SparkSession.builder.appName("SalesForecast").getOrCreate()

model = LinearRegressionModel.load("sales_prediction.model")

data = spark.createDataFrame([(2023,)], ["year"])
features = VectorAssembler(inputCols=["year"], outputCol="features").transform(data)

prediction = model.transform(features)
prediction.select("year", "prediction").show()
