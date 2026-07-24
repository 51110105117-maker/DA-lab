import pandas as pd
print("Pradeep chawda - 0863cs231119")
d1 = [10,20,30,40,50,60,70,80,90,100,110,120,130]
s1 = pd.Series(d1)
print(s1)
print('top n data ')
print(s1.head(3))
print('bottom n data ')
print(s1.tail(3))