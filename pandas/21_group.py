import pandas as pd

data = {
    "Name":['Arun', 'Varun', 'karun', 'Narun', 'Marun'],
    "Age":[28, 34, 22, 34, 28],
    "Salary":[10000, 20000, 30000, 94390, 43289]
}

df = pd.DataFrame(data)
grouped = df.groupby("Age")["Salary"].sum()
print(grouped)


"""
df.groupby("Age)
age = 22 > [30000]
age = 28 [10000, 43289]
age = 34 [20000, 94390]

"""