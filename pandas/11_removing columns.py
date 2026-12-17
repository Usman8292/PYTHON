# Removing columns, rows inside the data frame

import pandas as pd
data={
    "Name":['Ram', 'Usman', 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, 34, 56, 77, 44, 54],
    "Salary":[7435, 438, 7698, 7458, 8763,4243],
    "Performance_score":[45, 67, 34, 23, 13, 89]
    
}

df = pd.DataFrame(data)
print(df)

# df.drop(column = [column_name], inplace=True)
#1--remove the single column
print("Modified Data")
#df.drop(columns = ["Performance_score"], inplace = True)
# And remove for multiple column
df.drop(columns = ["Performance_score", "Age"], inplace = True)
print(df)