from src.pipelines.product_pipeline import ProductPipeline
from src.utils.logger import get_logger

# Get project logger for startup/failure status logs.
logger = get_logger(__name__)


def main() -> None:
    try:
        # Create pipeline object and run it using Template Method flow.
        logger.info("Starting ProductPipeline")
        pipeline = ProductPipeline()
        pipeline.run()
        logger.info("ProductPipeline completed successfully")
    except Exception:
        # Log complete stack trace if anything fails.
        logger.exception("ProductPipeline failed")
        raise


if __name__ == "__main__":
    main()
