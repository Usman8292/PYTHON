#dropna()

#df.dropna(axis = )
#axis =1 menas remove columns of missing value
#axis = 0 means remove columns in missing value

import pandas as pd
data={
    "Name":['Ram', None, 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, None, 56, 77, 44, 54],
    "Salary":[7435, None, 7698, 7458, 8763,4243],
    "Performance_score":[45, None, 34, 23, 13, 89]
    
}

df = pd.DataFrame(data)
print(df)

#df.dropna(inplace=True) 
#fill the value in place of none
# fillna[value, inplace=True]

df.fillna(0, inplace = True) # fillna use for fillthe defaultvalue
print(df)
