#update columns
#how to update any data

import pandas as pd
data={
    "Name":['Ram', 'Usman', 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, 34, 56, 77, 44, 54],
    "Salary":[7435, 4538, 7698, 7458, 8763,4243],
    "Performance score":[45, 67, 34, 23, 13, 89]
    
}

df = pd.DataFrame(data)
print(df)

# .loc[]-- excess to speecific column
#df.loc[row_index, "column_name"]= new_value

df.loc[0, "Salary"] = 55000
print(df)

# increasing salaryby 5 percent
df["Salary"] = df["Salary"] * 1.05
print(df)