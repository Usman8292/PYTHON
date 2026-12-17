#we use filtered in pandas basically select only those row which satisfy any condition
#for single condition
import pandas as pd
data={
    "Name":['Ram', 'Usman', 'Vdjd','Yhidf', 'jagdish','Iahf'],
    "Age":[10, 34, 56, 77, 44, 54],
    "Salary":[74350, 438, 76498, 57458, 8763,69243],
    "Performance_score":[45, 67, 34, 23, 13, 89]
    
}

df = pd.DataFrame(data)

high_salary = df[df["Salary"] >50000]
print("Employees with salary > 500000")
print(high_salary) 


# for multiple condition
# filtering rows salary > 50k & age > 30

filtered = df[(df['Age']>30) & (df['Salary']>50000)]
print("Employee list Age > 30 + salary >50000")
print(filtered)

#using OR codition 

filtered_or = df[(df['Age']>33) | (df['Performance_score']>90)]
print("Employee older than 35 OR Performance_score > 90")
print(filtered_or)