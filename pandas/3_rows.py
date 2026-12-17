# head() and tail() are two methods in pandas

# head(n)
# head() 5 rows display of top
# tail(n)
#tail() 5 rows display of bottom

import pandas as pd
df=pd.read_json("sample_Data.json")

print('Display 10 rows of first')
print(df.head(10))

print('Display 10 rows of last')
print(df.tail(10))


