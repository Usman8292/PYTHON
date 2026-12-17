import pandas as pd

data = {
    "Time":[1,2, 3, 4, 5],
    "value":[10, None, 30, None, 50] 
}

df = pd.DataFrame(data)
print("Before interpolution")
print(df)

df['value'] = df['value'].interpolate(method="linear")
#df['value'] = df['value'].interpolate(method="Time")
print("after interpolate")
print(df)

