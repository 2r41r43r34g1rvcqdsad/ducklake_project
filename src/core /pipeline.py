from abc import ABC, abstractmethod

class BasePipeline(ABC):


    def run(self): # Method to run the pipeline
        """ Template method defining the pipeline execution flow. """
        self.extract() # Call the extract method to get the raw data

        self.transform() # Call the transform method to process the data
        self.load() # Call the load method to save the processed data

    @abstractmethod
    def extract(self): # Abstract method for data extraction    
        """ Extract raw data from the source. Must be implemented by subclasses. """
        pass # Placeholder for the extract method implementation


    @abstractmethod
    def transform(self): # Abstract method for data transformation
        """ Transform the extracted data. Must be implemented by subclasses. """
        pass # Placeholder for the transform method implementation

    @abstractmethod
    def load(self): # Abstract method for data loading    
        """ Load the transformed data to the destination. Must be implemented by subclasses. """
        pass # Placeholder for the load method implementation
