from abc import ABC, abstractmethod

# Abstract class + abstract method to enforce consistency across design_pattern stages
class PipelineStage(ABC):

    @abstractmethod
    def process(self, data):
        pass