from abc import ABC, abstractmethod

class StatisticalMethod(ABC):
    @abstractmethod
    def fit(self, data):
        pass

    @abstractmethod
    def result(self):
        pass