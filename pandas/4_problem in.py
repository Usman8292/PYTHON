#1_we do not know which one of the column and row
#2_what type of
#3_missing data
# info method use for fix this problem
import pandas as pd

data={
    "Name":['Ram', 'shyam', 'Ghannsyam'],
    "Age":[10,20,30],
    "City":['Nagpur', 'Mumbai', 'Delhi']
} 
df = pd.DataFrame(data)

print('Displaying the info of the data set')
print(df.info())