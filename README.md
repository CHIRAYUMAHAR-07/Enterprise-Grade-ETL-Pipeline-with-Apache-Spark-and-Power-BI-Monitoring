# Project Title: Enterprise-Grade ETL Pipeline with Apache Spark and Power BI Monitoring

# Overview :
This project showcases a robust ETL (Extract, Transform, Load) pipeline built using Apache Spark on Google Colab, with SQL-based transformations, Delta Lake storage, and Power BI dashboarding for real-time monitoring. It simulates a retail data ingestion workflow and demonstrates best practices in data engineering, observability, and business intelligence.

# Objectives : 
The primary goals of this project are:
1- To build a modular and scalable ETL pipeline using PySpark and Spark SQL.
2- To store transformed data in Delta Lake format, enabling ACID compliance and time travel.
3- To monitor pipeline health and performance using Power BI dashboards.
4- To ensure reproducibility, production readiness, and business relevance.

# Tech Stack : 
The pipeline is powered by Apache Spark for distributed data processing, with Delta Lake as the storage layer. Google Colab is used as the execution environment, simulating a cloud-based setup. Power BI is used for visualization and monitoring, with advanced DAX expressions and interactive filters. The project also includes simulated orchestration via notebook scheduling and DAG logic.

# Project Structure : 
The repository includes three core notebooks, each demonstrating a different flavor of the ETL pipeline:
1- ETL Pipeline with Apache Spark.ipynb – a full PySpark implementation with Delta Lake integration.
2- ETL Pipeline with Apache Spark Using SQL.ipynb – a SQL-centric version using Spark SQL for transformations.
3- ETL Pipeline with Apache Spark - Colab.ipynb – a lightweight, Colab-compatible version for quick prototyping.

# Power BI Dashboard : 
The dashboard provides real-time observability into the ETL pipeline. It includes:
1- Status cards for each ETL stage (Extract, Transform, Load), showing success or failure.
2- Row count comparisons between raw and transformed datasets.
3- Error logs capturing null values, schema mismatches, and failed records.

# Notebook Breakdown :
1- ETL Pipeline with Apache Spark.ipynb
This notebook demonstrates a complete ETL workflow using PySpark. It begins by configuring a Spark session with Delta Lake support. Raw data is ingested from a CSV file into a Spark DataFrame. The transformation logic includes null handling, type casting, deduplication, and business rule application (such as revenue calculation and category mapping). The cleaned data is then written to Delta Lake, enabling schema enforcement and partitioning. A final validation step reads back the Delta Table to confirm schema integrity and row counts.

2- ETL Pipeline with Apache Spark Using SQL.ipynb
This version focuses on SQL-based transformations. DataFrames are registered as temporary views, and all transformation logic is expressed using Spark SQL queries. This includes joins, aggregations, and filtering. The final output is stored in Delta format. The notebook also demonstrates schema evolution, showing how Delta Lake handles changes in column structure over time. This approach is ideal for teams with strong SQL skills who want to contribute to pipeline logic without deep PySpark knowledge.

3- ETL Pipeline with Apache Spark - Colab.ipynb
Designed for quick demos and prototyping, this notebook installs Spark and Delta Lake using Colab magic commands. It runs a simplified version of the ETL pipeline, focusing on core concepts like ingestion, transformation, and Delta Lake writing. The final output is previewed using Spark SQL queries. This notebook is perfect for educational walkthroughs or lightweight testing.

# Dataset Description : 
The dataset simulates retail transactions, including fields like transaction ID, product ID, category, price, quantity, timestamp, and store location. It supports use cases such as revenue calculation, category-wise sales aggregation, and time-series analysis. Due to its large size, only a subset is processed in the notebooks, but the structure supports full-scale ingestion.

# Key Concepts Explained : 
1- Delta Lake is a storage layer that brings ACID transactions to Apache Spark. It supports time travel, schema enforcement, and upserts, making it ideal for production-grade pipelines.
2- Spark SQL vs PySpark offers two paradigms for data transformation. PySpark provides Pythonic control and flexibility, while Spark SQL enables declarative logic that's accessible to analysts and easier to audit.
3- ETL Monitoring involves tracking pipeline health through metrics like row counts, null percentages, error logs, and refresh timings. These metrics are visualized in Power BI to ensure transparency and reliability.

# Business Relevance : 
This project simulates a real-world data engineering workflow for a retail company. It ensures data reliability through Delta Lake, enables cross-functional collaboration via SQL logic, and provides real-time observability through Power BI. The architecture is scalable and cloud-ready, making it suitable for deployment on platforms like Databricks, AWS Glue, or Snowflake.

# How to Run Locally : 
To run the project:
1- Clone the repository.
2- Open the notebooks in Google Colab or Jupyter.
3- Upload the CSV dataset to your runtime.
4- Execute the cells sequentially to run the ETL pipeline.
5- Open the Power BI dashboard and connect it to the output Delta tables (if running locally).


# Next Steps : 
Future enhancements could include:
1- Integrating Apache Airflow for DAG orchestration.
2- Adding Great Expectations for data quality checks.
3- Deploying the pipeline on cloud platforms for scalability.
4- Publishing the dashboard to Power BI Service with scheduled refresh.


# Final Thoughts : 
This project reflects your strengths in scalable data engineering, SQL and PySpark fluency, business-focused dashboarding, and production-readiness. It’s a powerful showcase for recruiters and collaborators alike.

![ETL Monitoring Power BI Dashboard_page-0001](https://github.com/user-attachments/assets/8a9a82b9-9931-4273-ad5a-e91bcd1dff84)
Refresh duration metrics for each stage, calculated using DAX.

Interactive filters for date ranges, pipeline stages, and source systems.
