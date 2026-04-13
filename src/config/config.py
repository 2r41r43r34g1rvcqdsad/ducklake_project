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

# Product API configuration.
# Paste your real API URL in PRODUCT_API_URL (or set PRODUCT_API_URL env var).
PRODUCT_API_URL = os.getenv("PRODUCT_API_URL", "https://www.searchapi.io/api/v1/search?api_key=umAHQUswnZSxLbFdQWThWFA7&engine=google_rank_tracking&q=rank+tracker")
# Optional: when API response is {"data": [...]}, set PRODUCT_API_DATA_KEY="data".
PRODUCT_API_DATA_KEY = os.getenv("PRODUCT_API_DATA_KEY", "")
# Timeout in seconds for the API call.
PRODUCT_API_TIMEOUT_SECONDS = int(os.getenv("PRODUCT_API_TIMEOUT_SECONDS", "30"))

# Ensure required directories exist at startup.
for path in (DATA_DIR, BRONZE_DIR, SILVER_DIR, GOLD_DIR, os.path.dirname(LOG_FILE), os.path.dirname(STATE_FILE)):
    os.makedirs(path, exist_ok=True)
