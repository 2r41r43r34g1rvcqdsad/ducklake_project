import os 
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) # Get the parent directory of the current file's directory, which is the project

# now we will defiine the path to the config file 

DATA_DIR = os.path.join(BASE_DIR, "data") # Path to the data directory
BRONZE_DIR = os.path.join(DATA_DIR, "bronze") # Path to the bronze layer
SILVER_DIR = os.path.join(DATA_DIR, "silver") # path to the silver layer 
GOLD_DIR = os.path.join(DATA_DIR, "gold") # paht to the gold layer 

STATE_FILE = os.path.join(BASE_DIR, "state", "pipeline_state.json") # Path to the state file for tracking pipeline progress
LOG_FILE = os.path.join(BASE_DIR, "logs", "pipeline.log") # Path to the log file for recording pipeline execution details