# how to modify of any data in the dataframe
#we use insert method 
# Adding columns
import pandas as pd
data={
    "Name":['Ram', 'ksag', 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, 34, 56, 77, 44, 54],
    "Salary":[7435, 438, 7698, 7458, 8763,4243],
    "Performance score":[45, 67, 34, 23, 13, 89]
    
}

df = pd.DataFrame(data)
#add a new column in our data
# 1.use of square brackets df["Column_name"]=some_Data
print(df)
df["Bonus"] = df["Salary"]*0.1 #10 percent of salary
print(df)

# second method to use inserted method
# df.inserted(loc, "Comumn_name", [data])
df.insert(0, "Employee ID", [10,20,30,40,50,60])
print(df)
