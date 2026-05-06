import numpy as np
from .base import StatisticalMethod

class Mean(StatisticalMethod):
    def __init__(self):
        self._mean = None

    def fit(self, data):
        self._mean = np.mean(data)

    def result(self):
        return self._mean


class Variance(StatisticalMethod):
    def __init__(self):
        self._variance = None

    def fit(self, data):
        self._variance = np.var(data, ddof=1)

    def result(self):
        return self._variance