from src.core.pipeline import BasePipeline
from src.ingestion.extractor_factory import ExtractorFactory
from src.transformation.bronze_to_silver import BronzeToSilverTransformer
from src.utils.logger import get_logger

# Product Pipeline implementation.
# This class inherits BasePipeline and follows the Template Method Design Pattern:
# run() is defined in BasePipeline, while extract/transform/load are implemented here.

logger = get_logger(__name__)  # Logger for pipeline execution details.

class ProductPipeline(BasePipeline):
    def __init__(self):
        # Factory Design Pattern in action:
        # factory returns the correct extractor object based on source type.
        self.extractor = ExtractorFactory.get_extractor("api")
        # Transformer object handles Bronze -> Silver processing.
        self.transformer = BronzeToSilverTransformer()
        # Keep intermediate paths so each step can pass output to next step.
        self._bronze_path = None
        self._silver_path = None

    def extract(self):
        # Step 1: Extract source data and save into bronze layer.
        logger.info("Step: extracting product data")
        self._bronze_path = self.extractor.extract()

    def transform(self):
        # Step 2: Transform bronze file to silver file.
        logger.info("Step: transforming bronze data to silver")
        if not self._bronze_path:
            raise RuntimeError("Cannot transform before extraction.")
        self._silver_path = self.transformer.transform(self._bronze_path)

    def load(self):
        # Step 3: Load/finalize stage.
        # Here load means finalize and report destination path in logs.
        logger.info("Step: loading/finalizing pipeline output")
        if not self._silver_path:
            raise RuntimeError("Cannot load before transformation.")
        logger.info("Final silver output file: %s", self._silver_path)
