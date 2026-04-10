from loguru import logger 
from src.config.config import LOG_FILE # Import the LOG_FILE path from the configuration file
logger.add(LOG_FILE, rotation = "10 MB", retention = "2 days ", compression = "zip") # Configure loguru to write logs to a file with rotation, retention, and compression settings
def get_logger(): # Function to get the configured logger
    return logger # Return the logger instance for use in other parts of the application