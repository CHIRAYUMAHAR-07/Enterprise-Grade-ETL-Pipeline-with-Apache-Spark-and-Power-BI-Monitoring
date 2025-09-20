
# ETL Pipeline with Apache Spark — Complete Code & Visualizations

## 1. Installations
!pip install pyspark
!pip install seaborn

## 2. Initialize Spark Session
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ETL Pipeline with Apache Spark").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

## 3. Upload Dataset
from google.colab import files
uploaded = files.upload()

import io
import pandas as pd

df_pd = pd.read_csv(io.BytesIO(uploaded['Unemployment_Rate_upto_11_2020.csv']))
df_pd.head()

## 4. Convert to Spark DataFrame
df = spark.createDataFrame(df_pd)
df.printSchema()
df.show(5)

## 5. Data Cleaning
from pyspark.sql.functions import col

df = df.withColumnRenamed("Region", "region") \
       .withColumnRenamed(" Date", "date") \
       .withColumnRenamed(" Estimated Unemployment Rate (%)", "unemployment_rate")
df = df.dropna()
df.show(5)

## 6. Spark SQL Table
df.createOrReplaceTempView("unemployment_data")

spark.sql("""
SELECT region, AVG(unemployment_rate) as avg_rate
FROM unemployment_data
GROUP BY region
ORDER BY avg_rate DESC
""").show()

## 7. Advanced Transformations (Window)
from pyspark.sql.window import Window
from pyspark.sql.functions import avg, round

windowSpec = Window.partitionBy("region").orderBy("date")
df = df.withColumn("moving_avg_rate", round(avg("unemployment_rate").over(windowSpec), 2))
df.show(10)

## 8. Save the Transformed Data
df.write.csv("/content/cleaned_unemployment_data.csv", header=True, mode='overwrite')

## 9. Visualizations
df_pd = df.toPandas()

import matplotlib.pyplot as plt
plt.figure(figsize=(12,6))
for region in df_pd['region'].unique():
    sub_df = df_pd[df_pd['region'] == region]
    plt.plot(sub_df['date'], sub_df['unemployment_rate'], label=region)
plt.title("Unemployment Rate Over Time by Region")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()

import seaborn as sns
pivot_df = df_pd.pivot_table(index='region', columns='date', values='unemployment_rate')
plt.figure(figsize=(12,8))
sns.heatmap(pivot_df, cmap="YlGnBu", linecolor='white', linewidths=0.1)
plt.title("Heatmap of Unemployment Rate by Region Over Time")
plt.show()

## 10. Custom UDF
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType

def risk_level(rate):
    if rate >= 10:
        return "High"
    elif rate >= 5:
        return "Moderate"
    else:
        return "Low"

risk_udf = udf(risk_level, StringType())
df = df.withColumn("risk_category", risk_udf(col("unemployment_rate")))
df.select("region", "date", "unemployment_rate", "risk_category").show(10)

## 11. Download Cleaned Data
from google.colab import files
files.download('/content/cleaned_unemployment_data.csv')
