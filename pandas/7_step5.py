#1_select specific column(how to select a specific column )
#2_filter rows 
#3_combine multiple conditions(we buy a mobile phone but I want chief mobile but better bettery, ghraphic etc)
import pandas as pd
data={
    "Name":['Ram', 'Usman', 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, 34, 56, 77, 44, 54],
    "Salary":[7435, 438, 7698, 7458, 8763,4243],
    "Performance score":[45, 67, 34, 23, 13, 89]
}

df = pd.DataFrame(data)

print("Sample DataFrame")
print(df)


#for select single columns
print("Names (Single column return series)")
# Name = df["Name"]
print(df["Name"])
print(df["Age"])
#print(name)



# selecting multiplr column

subset = df[["Name","Salary","Age"]]
print("\nsubset with Name , Salary and age")
print(subset)