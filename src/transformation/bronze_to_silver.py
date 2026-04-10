from datetime import datetime
from pathlib import Path

import duckdb

from src.config.config import BRONZE_DIR, SILVER_DIR
from src.utils.logger import get_logger

logger = get_logger(__name__)


class BronzeToSilverTransformer:
    # This class handles Bronze -> Silver layer transformation.
    # We use DuckDB SQL so data-cleaning logic is explicit and easy to extend.
    def transform(self, input_path: str) -> str:
        source = Path(input_path)
        if not source.exists():
            raise FileNotFoundError(f"Input file not found: {source}")

        logger.info("Starting bronze->silver transformation for %s", source)
        output_path = Path(SILVER_DIR) / f"products_silver_{datetime.now().strftime('%Y%m%d_%H%M%S')}.parquet"

        # Escape single quotes so file paths stay safe inside SQL strings.
        source_sql = str(source).replace("'", "''")
        output_sql = str(output_path).replace("'", "''")

        # Using in-process DuckDB engine for fast local transformations.
        con = duckdb.connect()
        try:
            con.execute(
                f"""
                COPY (
                    SELECT
                        id,
                        name,
                        CAST(price AS DOUBLE) AS price,
                        timestamp
                    FROM read_parquet('{source_sql}')
                    WHERE price > 0
                ) TO '{output_sql}' (FORMAT 'parquet');
                """
            )
        finally:
            # Always close connection even if query fails.
            con.close()

        logger.info("Transformation complete and saved to %s", output_path)
        return str(output_path)
