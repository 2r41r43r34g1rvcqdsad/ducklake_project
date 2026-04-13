import polars as pl
import requests
from datetime import datetime
from pathlib import Path

from src.ingestion.base_extractor import BaseExtractor
from src.config.config import (
    BRONZE_DIR,
    PRODUCT_API_DATA_KEY,
    PRODUCT_API_TIMEOUT_SECONDS,
    PRODUCT_API_URL,
)
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ProductApiExtractor(BaseExtractor):
    # Concrete extractor implementation.
    # This now calls a real API and writes the response data into Bronze layer.
    def extract(self) -> str:
        logger.info("Starting data extraction from product API: %s", PRODUCT_API_URL)

        # Guard check so we fail early if URL is not configured yet.
        if "paste-your-product-api-url-here" in PRODUCT_API_URL:
            raise ValueError(
                "Please set PRODUCT_API_URL in src/config/config.py or as env var PRODUCT_API_URL."
            )

        # Call the real API endpoint and parse JSON payload.
        response = requests.get(PRODUCT_API_URL, timeout=PRODUCT_API_TIMEOUT_SECONDS)
        response.raise_for_status()
        payload = response.json()

        # Convert payload to a row-list even if response shape is dict or nested dict.
        source_rows = self._extract_rows(payload)
        data = []
        for index, row in enumerate(source_rows, start=1):
            normalized = self._normalize_row(row, index)
            data.append(normalized)

        if not data:
            raise ValueError("API returned no usable records.")

        # Convert records to a dataframe and write to Bronze layer as parquet.
        df = pl.DataFrame(data)
        file_path = Path(BRONZE_DIR) / f"products_{datetime.now().strftime('%Y%m%d_%H%M%S')}.parquet"
        df.write_parquet(file_path)

        logger.info("Data extraction complete, wrote %s rows to %s", df.height, file_path)
        return str(file_path)

    def _extract_rows(self, payload):
        # If API directly returns a list: [{...}, {...}]
        if isinstance(payload, list):
            return payload

        # If API returns dict and user defined a data key like "data" or "products".
        if isinstance(payload, dict):
            if PRODUCT_API_DATA_KEY:
                value = payload.get(PRODUCT_API_DATA_KEY)
                if isinstance(value, list):
                    return value

            # Try common keys automatically.
            for key in ("data", "products", "items", "results"):
                value = payload.get(key)
                if isinstance(value, list):
                    return value

            # If dict itself is one product object, wrap as single item.
            return [payload]

        # Unsupported payload shape.
        raise ValueError(f"Unsupported API response type: {type(payload)}")

    def _normalize_row(self, row, fallback_id: int):
        # Normalize fields so downstream transform always has expected columns.
        if not isinstance(row, dict):
            row = {"raw_value": row}

        product_id = row.get("id", row.get("product_id", fallback_id))
        name = row.get("name", row.get("title", f"Product_{fallback_id}"))
        price = self._to_float(row.get("price", row.get("amount", row.get("cost", 0.0))))
        timestamp = row.get(
            "timestamp",
            row.get("created_at", row.get("updated_at", datetime.now().isoformat())),
        )

        return {
            "id": product_id,
            "name": str(name),
            "price": price,
            "timestamp": str(timestamp),
        }

    def _to_float(self, value):
        # Safe numeric parsing for price values coming as int/float/string.
        try:
            return float(value)
        except (TypeError, ValueError):
            return 0.0
