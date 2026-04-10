from src.pipelines.product_pipeline import ProductPipeline
from src.utils.logger import get_logger

logger = get_logger(__name__)


def main() -> None:
    try:
        logger.info("Starting ProductPipeline")
        pipeline = ProductPipeline()
        pipeline.run()
        logger.info("ProductPipeline completed successfully")
    except Exception:
        logger.exception("ProductPipeline failed")
        raise


if __name__ == "__main__":
    main()
