#aggregation-- aggregation involves summary statisticts menas---- find sum, mean, 
"""df["column name"],mean()
df["column name"],sum()
df["column name"],min()
df["column name"],max()
"""

import pandas as pd

data = {
    "Name":['Arun', 'Varun', 'karun'],
    "Age":[37, 29, 30],
    "Salary":[10000, 20000, 30000]
}

df = pd.DataFrame(data)

avg_Salary = df['Salary'].mean()
print(avg_Salary)
