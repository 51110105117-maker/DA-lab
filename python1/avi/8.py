import pandas as pd
print( "Pradeep chawda - 08663cs231119")
d1 = {'name'   : ['a','b','c','d','e'],
      'dept'   : ['sales','office','IT','marketing','accountant'],
      'salary' : [1000,2000,3000,1500,2000],
      'city'   : ['i','d',None,'m','k'],
      'gender' : ['m','m','f','m','f']
      }
df = pd.DataFrame(d1)
pd.set_option('display.max_columns', None)
print(df)
df.index = [f'E_ID{i+1}' for i in range(len(df))]
print(df)