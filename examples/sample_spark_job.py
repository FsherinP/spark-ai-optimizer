from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Example").getOrCreate()

df = spark.read.csv("input.csv")

data = df.collect()

df2 = df.join(df, on="id")

df3 = df.repartition(10)

df3.write.mode("overwrite").parquet("output")
