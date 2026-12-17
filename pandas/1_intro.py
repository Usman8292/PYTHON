# Who created pandas and why
#--Wes McKinney , a data scientist and software developer , creatd pandas in 2008


# reason for Cteation-- .While working at AQR capital management was faced challanges analazying large finincial datasets .  and Existing tools like excel were inefficient for large-scale data cleraing and analysis

# What is pandas--.pandas is a powerfull and popular python library designed for data manupulation (cleraing, transforming , and structuring data) data analysis (finding patterns, trends, and insights).. it simplifies working with structured datasets like tables, spreadsheets, or time-series data

# Key pandas concept-- 
# series-- A series is a one dimmension labeled array that can hold any data type : integers , floats , strings , or even python ojects . Each element in the series has a unique  label called an index.


import pandas as pd

# read data from CSV file into a dataframe
df = pd.read_csv(r"C:\Users\lenovo\Downloads\job_salary_prediction_dataset.csv")#r stands for row its work like escape character(\n, \t) 
#df = pd.read_excel("SampleSuperStore.xlsx")
#df = pd.read_json("Sample_Data.json")
print(df)
