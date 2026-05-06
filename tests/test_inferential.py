import unittest
import numpy as np
from stats.inferential import TTest

class TestInferential(unittest.TestCase):

    def test_ttest(self):
        data1 = np.array([1, 2, 3, 4, 5])
        data2 = np.array([5, 6, 7, 8, 9])

        t = TTest()
        t.fit(data1, data2)
        result = t.result()

        self.assertTrue("t_statistic" in result)
        self.assertTrue("p_value" in result)
        self.assertLess(result["p_value"], 0.05)


if __name__ == "__main__":
    unittest.main()