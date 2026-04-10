from typing import Optional

from src.core.pipeline import BasePipeline
from src.ingestion.extractor_factory import get_extractor
from src.transformation.bronze_to_silver import BronzeToSilverTransformer
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ProductPipeline(BasePipeline):
    def __init__(self) -> None:
        self.extractor = get_extractor("product_api")
        self.transformer = BronzeToSilverTransformer()
        self._bronze_path: Optional[str] = None
        self._silver_path: Optional[str] = None

    def extract(self) -> None:
        self._bronze_path = self.extractor.extract()

    def transform(self) -> None:
        if not self._bronze_path:
            raise RuntimeError("Cannot transform before extraction.")
        self._silver_path = self.transformer.transform(self._bronze_path)

    def load(self) -> None:
        if not self._silver_path:
            raise RuntimeError("Cannot load before transformation.")
        logger.info("Load step complete. Final silver output: %s", self._silver_path)
