from abc import ABC, abstractmethod 


class BaseExtractor(ABC):
    @abstractmethod
    def extract(self) -> str:
        """Extract raw data from the source and return the saved path."""
        raise NotImplementedError
