from abc import ABC, abstractmethod


class BasePipeline(ABC):
    def run(self) -> None:
        """Template method defining the pipeline execution flow."""
        self.extract()
        self.transform()
        self.load()

    @abstractmethod
    def extract(self) -> None:
        """Extract raw data from the source."""
        raise NotImplementedError

    @abstractmethod
    def transform(self) -> None:
        """Transform the extracted data."""
        raise NotImplementedError

    @abstractmethod
    def load(self) -> None:
        """Load transformed data to the destination."""
        raise NotImplementedError
