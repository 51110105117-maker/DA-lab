import pandas as pd
import numpy as np
print("pradeep chawda - 0863cs231119")
data = {
    'Name': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'],
    'Age': [21, 22, 20, 23, 24, 22, 21, 23, 22, 24],
    'Marks': [85, 90, 78, 88, 92, 76, 84, 89, 91, 87],
    'Salary': [30000, 32000, 28000, 35000, 37000, 29000, 31000, 36000, 34000, 33000],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR', 'IT', 'Finance', 'HR', 'IT', 'Finance']
}

df = pd.DataFrame(data)

pd.set_option('display.max_columns', None)

print(df)

print(df['Marks'].quantile(0.25))
print(df['Marks'].quantile(0.50))
print(df['Marks'].quantile(0.75))

# or
print(df['Marks'].quantile([0.25, 0.50, 0.75]))

print()

print(df.quantile(numeric_only=True))