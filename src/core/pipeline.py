from abc import ABC, abstractmethod


class BasePipeline(ABC):
    # This base class follows the Template Method Design Pattern.
    # Child pipeline classes must implement each step, but execution order stays fixed here.
    def run(self) -> None:
        """Template method defining the pipeline execution flow."""
        # Step 1: extract raw/source data
        self.extract()
        # Step 2: transform/clean/process the data
        self.transform()
        # Step 3: load/store the final processed result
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
