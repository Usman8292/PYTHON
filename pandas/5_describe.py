# step1- sample data frame
import pandas as pd
data={
    "Name":['Ram', 'Usman', 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, 34, 56, 77, 44, 54],
    "Salory":[7435, 438, 7698, 7458, 8763,4243],
    "Performance score":[45, 67, 34, 23, 13, 89],
}

df=pd.DataFrame(data)

print("Sample Dataframe")
print(df)
print('Descriptive Statisticts')
#In Pandas, the describe() method is used to get a quick statistical summary of your dataset. It helps you understand your data without writing multiple lines of code.
#In others words we can say the describe() method seen the quick summary. And basically it is used for large dataset
print(df.describe())