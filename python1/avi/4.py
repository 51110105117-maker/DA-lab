import pandas as pd
print("Pradeep chawda - 0863cs231119")
d1 = {'a': 1,
      'b': 2,
      'c': 3,
      'd': 4,
      'e': 5}
s1 = pd.Series(d1, dtype='object')
print(s1)
s1['c'] = 'hello'
print(s1)