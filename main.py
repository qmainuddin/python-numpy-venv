import pandas as pd
from stats.descriptive import Mean, Variance
from stats.inferential import TTest

df = pd.read_csv("data/sample_data.csv")

group_A = df[df["group"] == "A"]["value"]
group_B = df[df["group"] == "B"]["value"]

# Mean
mean_calc = Mean()
mean_calc.fit(group_A)
print("Mean (Group A):", mean_calc.result())

# Variance
var_calc = Variance()
var_calc.fit(group_A)
print("Variance (Group A):", var_calc.result())

# T-Test
ttest = TTest()
ttest.fit(group_A, group_B)
print("T-Test:", ttest.result())