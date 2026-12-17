"""
vertically(row-wise)
horizontally(column-wise)

pd.concate([df1, df2, axis=0, ignore_index=True])
[df1, df2] -- which two dataframe which concatenate
axis = 0-- row-wise stack
axis = 1 -- column-wise stack
ignore_indes = True -- doing index reset which make the combine data frame
"""

# vertically
import pandas as pd
df_Region1 = pd.DataFrame({
    "customerID":[1, 2],
    "Name":["Gopal", "Raju"]
})

#region 2
df_Region2 = pd.DataFrame({
    "customerID":[3, 4],
    "Name":["shyam", "Baburao"]
})

# concatenate vertically

#df_concat = pd.concat([df_Region1, df_Region2], axis=0, ignore_index=True)
# for horizontically
df_concat = pd.concat([df_Region1, df_Region2], axis=1, ignore_index=True)
print(df_concat)

