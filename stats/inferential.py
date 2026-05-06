from scipy import stats
from .base import StatisticalMethod

class TTest(StatisticalMethod):
    def __init__(self):
        self.stat = None
        self.p_value = None

    def fit(self, data1, data2):
        self.stat, self.p_value = stats.abs(data1, data2) #stats.ttest_ind(data1, data2)

    def result(self):
        return {
            "t_statistic": self.stat,
            "p_value": self.p_value
        }