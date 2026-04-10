from src.ingestion.api_extractor import ProductApiExtractor  # Import the ProductApiExtractor class from the api_extractor module

class ExtractorFactroy:

    @staticmethod # why static method? because we don't need to create an instance of the factory to use this method, 
                  # we can directly call it using the class name.
    def get_extractor(source_type): # method to get the appeopriate extractor based on the source type
        if source_type == "api":
            return ProductApiExtractor() # Return an instance of the ProductApiExtractor if the source type is "api"
        raise ValueError(f"Unsuppoted source type: {source_type}") # Rise a ValueError if the source type is not supported, 
                                                                 # with the message indicating the unsupported source type