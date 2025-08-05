# Databricks notebook source
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
import logging

# COMMAND ----------

# Initialize Spark Session
spark = SparkSession.builder.appName("DataTransformation").getOrCreate()

# COMMAND ----------

# Configuration
input_path = dbutils.widgets.get("input_path")
output_path = dbutils.widgets.get("output_path")

# COMMAND ----------

def read_raw_data(path):
    """Read raw data from Data Lake"""
    try:
        df = spark.read.format("delta").load(path)
        logging.info(f"Successfully read {df.count()} records from {path}")
        return df
    except Exception as e:
        logging.error(f"Error reading data from {path}: {str(e)}")
        raise

# COMMAND ----------

def clean_data(df):
    """Apply data cleaning transformations"""
    # Remove duplicates
    df_clean = df.dropDuplicates()
    
    # Handle null values
    df_clean = df_clean.fillna({
        "string_columns": "Unknown",
        "numeric_columns": 0
    })
    
    # Data type conversions
    df_clean = df_clean.withColumn("created_date", to_timestamp(col("created_date"), "yyyy-MM-dd HH:mm:ss"))
    
    return df_clean

# COMMAND ----------

def apply_business_logic(df):
    """Apply business transformations"""
    # Calculate derived columns
    df_transformed = df.withColumn("total_amount", col("quantity") * col("unit_price"))
    
    # Add audit columns
    df_transformed = df_transformed.withColumn("processed_timestamp", current_timestamp())
    df_transformed = df_transformed.withColumn("batch_id", lit(dbutils.widgets.get("batch_id")))
    
    return df_transformed

# COMMAND ----------

def write_processed_data(df, path):
    """Write processed data to Data Lake"""
    try:
        df.write.format("delta").mode("overwrite").save(path)
        logging.info(f"Successfully wrote {df.count()} records to {path}")
    except Exception as e:
        logging.error(f"Error writing data to {path}: {str(e)}")
        raise

# COMMAND ----------

# Main execution
if __name__ == "__main__":
    try:
        # Read raw data
        raw_df = read_raw_data(input_path)
        
        # Apply transformations
        clean_df = clean_data(raw_df)
        transformed_df = apply_business_logic(clean_df)
        
        # Write processed data
        write_processed_data(transformed_df, output_path)
        
        print("Data transformation completed successfully")
        
    except Exception as e:
        print(f"Pipeline failed: {str(e)}")
        raise