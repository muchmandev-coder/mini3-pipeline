from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, to_date
from datetime import datetime

spark = SparkSession.builder.appName("mini3").getOrCreate()

today = datetime.now().strftime("%Y-%m-%d")

# 1. Read raw
df = spark.read.option("header", True).csv("s3://muchdata2026/raw/")

# 2. Clean - Day 10 rules
df_clean = df.dropDuplicates(["itinerary_id"]) \
    .filter(col("itinerary_id").isNotNull()) \
    .withColumn("travel_date", to_date(col("travel_date"), "yyyy-MM-dd")) \
    .filter(col("price") > 0) \
    .withColumn("destination", trim(col("destination")))

# 3. Validation
print(f"Raw count: {df.count()}, Clean count: {df_clean.count()}")

# 4. Land dated parquet
df_clean.coalesce(1).write.mode("overwrite").parquet(
    f"s3://muchdata2026/clean/itinerary/date={today}/"
)

spark.stop()