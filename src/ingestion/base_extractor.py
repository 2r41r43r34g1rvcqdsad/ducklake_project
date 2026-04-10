from abc import ABC, abstractmethod 


class BaseExtractor(ABC):
    # Common extractor interface. Any new extractor source should implement this method.
    @abstractmethod
    def extract(self) -> str:
        """Extract raw data from the source and return the saved path."""
        raise NotImplementedError
