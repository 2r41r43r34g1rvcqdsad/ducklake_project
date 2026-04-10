import polars as pl
import random
from datetime import datetime

from src.ingestion.base_extractor import BaseExtractor
from src.config.config import BRONZE_DIR
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ProductApiExtractor(BaseExtractor):
    def extract(self) -> str:
        logger.info("Starting data extraction from product API")

        data = []
        for i in range(1, 21):
            data.append(
                {
                    "id": i,
                    "name": f"Product_{i}",
                    "price": round(random.uniform(10.0, 100.0), 2),
                    "timestamp": datetime.now().isoformat(),
                }
            )

        df = pl.DataFrame(data)
        file_path = BRONZE_DIR / f"products_{datetime.now().strftime('%Y%m%d_%H%M%S')}.parquet"
        df.write_parquet(file_path)

        logger.info("Data extraction complete, wrote %s rows to %s", df.height, file_path)
        return str(file_path)
