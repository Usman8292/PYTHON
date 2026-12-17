"""
1--how big is your dataset like how many column and row in the data set
2--what are the names of columns(if we know the name of column then we can modification in the column)
3_with the help shape and columns  
"""
# shape use to quick understand

import pandas as pd


data={
    "Name":['Ram', 'Usman', 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, 34, 56, 77, 44, 54],
    "Salory":[7435, 438, 7698, 7458, 8763,4243],
    "Performance score":[45, 67, 34, 23, 13, 89]
    
}

df=pd.DataFrame(data)

print(df)
print(f'Shape: {df.shape}')

print('Column Names: {df.columns}')
