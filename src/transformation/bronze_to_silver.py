# Here we will be defining the transfomation logic to move data form bronze to silver layer. This will include cleaning, 
# validation and strcturing of the data to make it ready for analysis and further processing.

import duckdb 
from src.config.config import BRONZE_DIR, SILVER_DIR # Import the paths for the bronze and silver layers from the configuration file
from src.utils.logger import get_logger # Import the logger instance for logging massages 

logger  = get_logger() # Get the logger instance for logging massages, which will allow us to recod 
# imortant events, errors, or information during the execution of our pipeline, which can be helpful for debugging and 
# monitoring the pipeline's perrfrmance.


class BronzeToSilverTransformer: 
    def transform(self): # Method to transform data from bronze to silver layer
        logger.info("Starting transformation form bonze to silver layer") # Log the start of the transformation process
        con = duckdb.connect() # Connect to DuckDB, which is an in-process SQL OLAP database management system
                               # that allows us to perform SQL queries on our data efficiently.   
        
        query = f"""
            CREATE OR REPLACE TABLE products_silver AS
             SELECT
                id, 
                name,
                CAST(price AS DOUBLE) as price,
                timestamp
            FROM '{BRONZE_DIR}/*.parquet'
                WHERE price > 0;
                """ # Define a SQL query to read data from the bronze layer, perform cleaning and validation
                   # (e.g., filtering out records with non-positive prices), and create a new table in the silver
                   #  layer with the cleaned data   
        con.execute(query)
        con.execute(f"""
                    COPY products_silver TO '{SILVER_DIR}/products_silver.parquet' (FORMAT 'parquet');
                    """) # Execute a SQL query to copy the transformed data from the silver table to 
                         # a Parquet file in the silver layer
        
        logger.info("Transformaion form bronze to silver layer completed and saved to silver layer") # Log the completion of 
                                                                       # the transformation process and the location of the saved file