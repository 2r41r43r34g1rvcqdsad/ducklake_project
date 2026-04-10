from src.ingestion.api_extractor import ProductApiExtractor


class ExtractorFactory:
    # Factory Design Pattern:
    # This class decides which extractor object should be created for a given source type.
    @staticmethod
    def get_extractor(source_type: str):
        source_key = source_type.strip().lower()
        if source_key in {"api", "product_api"}:
            return ProductApiExtractor()
        raise ValueError(f"Unsupported source type: {source_type}")


def get_extractor(source_type: str):
    # Keeping a helper function so callers can use simple function-based access.
    return ExtractorFactory.get_extractor(source_type)
