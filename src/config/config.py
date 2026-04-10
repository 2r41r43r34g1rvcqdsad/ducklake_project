import os

# Base project directory (root path used to build all project-relative locations).
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Data-lake layer directories.
DATA_DIR = os.path.join(BASE_DIR, "Data")
BRONZE_DIR = os.path.join(DATA_DIR, "bronze")
SILVER_DIR = os.path.join(DATA_DIR, "silver")
GOLD_DIR = os.path.join(DATA_DIR, "gold")

# State/log files used by pipeline runtime.
STATE_FILE = os.path.join(BASE_DIR, "state", "pipeline_state.json")
LOG_FILE = os.path.join(BASE_DIR, "logs", "pipeline.log")

# Ensure required directories exist at startup.
for path in (DATA_DIR, BRONZE_DIR, SILVER_DIR, GOLD_DIR, os.path.dirname(LOG_FILE), os.path.dirname(STATE_FILE)):
    os.makedirs(path, exist_ok=True)
