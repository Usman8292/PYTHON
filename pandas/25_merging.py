import  pandas as pd

# syntax --df.merge[df1, df2, on="column name", how="type of join"]
# df1, df2----mean which data frame whose will be merge
# how-- inner, outer, left, right

import pandas as pd

#customer dataframe
df_customer = pd.DataFrame({
    "customerID":[1, 2, 3],
    "Name":["Ramesh", "Suresh", "Kalpesh"]
})

# order dataframe()
df_order = pd.DataFrame({
    "customerID":[1, 2, 4],
    "orderAmount":[250, 450, 350]
})

#merge
df_merge = pd.merge(df_customer, df_order, on="customerID", how="inner")
#inner-- mean common in both
df_merge = pd.merge(df_customer, df_order, on="customerID", how="outer")
#outer menas ---if value not match then show this palce NaN
#print("inner join")
#print("outer join")
#df_merge = pd.merge(df_customer, df_order, on="customerID", how="left")
#print("left join")
df_merge = pd.merge(df_customer, df_order, on="customerID", how="right")
print("right join")
print(df_merge)


"""
5-- cross join --first dataframe rows(m) and second dataframe rows(n) then combine this (m*n)

1df = m rows
2df = n rows
m*n rows
"""