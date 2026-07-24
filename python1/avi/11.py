import pandas as pd
print("pradeep chawda - 0863cs231119")
df = pd.DataFrame({
    "A": [1, None, 3],
    "B": [4, 5, None]
})
print(df)
df_clean = df.dropna()
df_col = df.dropna(axis=1)
print('column removed : ', df_col)
df_all = df.dropna(how='all')
print(df_clean)