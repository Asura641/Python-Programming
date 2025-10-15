import pandas as pd
# Series
s = pd.Series([10,20,30])
print(s)
print()
# DataFrame
data = {'Name':['Alice','Bob'],'Age':[25,30]}
df = pd.DataFrame(data)
print(df)
print()
# Accessing data
print(df['Name'])
print()
print(df.iloc[0])