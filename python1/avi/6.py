import pandas as pd
print("Pradeep chawda - 0863cs231119")
d1 = [10,20,30,40,50,60,70,None,90,100,110,120,130]
s1 = pd.Series(d1)
print(s1)
print('data type        ', s1.dtype)
print('rows no          ', s1.shape)
print('dimension 1/2/3  ', s1.ndim)
print('total element    ', s1.size)
print('has None value   ', s1.hasnans)
print('is empty         ', s1.empty)