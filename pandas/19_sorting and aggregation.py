#sorting data
#which name start A come first after B, C------alphabatecially

#sorting data in 1 column
#syntax-- df.sort_values(by="Column_name", True, inplace=True)
# for ascendimg pass True and decending false
import pandas as pd

data = {
    "Name":['Arun', 'Varun', 'karun'],
    "Age":[37, 29, 30],
    "Salary":[10000, 20000, 30000]
}

df = pd.DataFrame(data)
#df.sort_values(by="Age", ascending=True, inplace=True)
# for multiple column
df.sort_values(by=['Age', 'Salary'], ascending=[True,False], inplace=True)
print("sorted age by Descending")
print(df)