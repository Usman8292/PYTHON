#we can create own data frame
import pandas as pd
data={
    "Name":['Ram', 'shyam', 'Ghannsyam'],
    "Age":[10,20,30],
    "City":['Nagpur', 'Mumbai', 'Delhi']
} 

df=pd.DataFrame(data)
print(df)
# we will save this dataframe in csv file
df.to_csv("output.csv")
#df.to_csv("output.csv", index=False)# for not seen index

#df.to_excel("output.xlsx", index=False)# Save in excel file

df.to_json("output.json", index=False)