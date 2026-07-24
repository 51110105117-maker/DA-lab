import pandas as pd
print("Pradeep chawda - 0863cs231119")
data = [10,20,30,40,50]   # data --> array / dict
index = ['mon','tue','wed','thur','fri']

s1 = pd.Series(data, index)
print(s1)


data1 = {'fruit':'apple',
         'climate':'cold',
         'price':120}

s2 = pd.Series(data1)
print(s2)