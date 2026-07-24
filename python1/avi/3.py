import pandas as pd
print("Pradeep chawda - 0863cs231119")
d1 = {'a': 1,
      'b': 2,
      'c': 3,
      'd': 4,
      'e': 5, }

s1 = pd.Series(d1)
print(s1)
print(s1['a':'c'])
print(s1[2:5])