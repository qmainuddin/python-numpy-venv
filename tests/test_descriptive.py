import unittest
import numpy as np
from stats.descriptive import Mean, Variance

class TestDescriptive(unittest.TestCase):

    def test_mean(self):
        data = np.array([1, 2, 3, 4, 5])
        m = Mean()
        m.fit(data)
        self.assertEqual(m.result(), 3.0)

    def test_variance(self):
        data = np.array([1, 2, 3, 4, 5])
        v = Variance()
        v.fit(data)
        self.assertAlmostEqual(v.result(), 2.5)


if __name__ == "__main__":
    unittest.main()