import pandas as pd
data={
    "Name":['Ram', None, 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, None, 56, 77, 44, 54],
    "Salary":[7435, None, 7698, 7458, 8763,4243],
    "Performance_score":[45, None, 34, 23, 13, 89]
    
}

df = pd.DataFrame(data)
print(df)
#interpolate method -- linear, polynomial, time
df.interpolate(method='linear', axix=0, inplace=True)
#axis0-- Rows , axis1-- column
print(df)