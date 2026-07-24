import pandas as pd
import numpy as np
print("Pradeep Chawda - 0863CS231119")

df = pd.DataFrame({
    'name': ['id' + str(i) for i in range(1000)],
    'maths': np.random.randint(60, 100, 1000),
    'science': np.random.randint(60, 100, 1000),
    'english': np.random.randint(60, 100, 1000),
    'attendance': np.random.randint(30, 100, 1000),
})

print(df)
print('--' * 20)

sorted_df = df.sort_values(by="maths")
print(sorted_df)

print('--' * 20)

sort_df = df.sort_values(by="maths", ascending=False)
print(sort_df)

print('--' * 20)

sorted_df = df.sort_values(by=["maths", "science"], ascending=[False, True])
print(sorted_df)