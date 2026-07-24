import pandas as pd
import numpy as np

np.random.seed(0)

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    else:
        return "D"

df = pd.DataFrame({
    "Name": ["Id" + str(i) for i in range(1000)],
    "Maths": np.random.randint(40, 100, 1000),
    "Science": np.random.randint(40, 100, 1000),
    "English": np.random.randint(40, 100, 1000),
    "Attendance": np.random.randint(60, 100, 1000),
})

df["Eligibility"] = df["Attendance"].apply(lambda x: "Eligible" if x >= 85 else "Not Eligible")

print(df)

df["Total"] = df[["Maths", "Science", "English"]].sum(axis = 1)

df["Percentage"] = df["Total"] /3

df["Grade"] = df["Percentage"].apply(grade)

df["Eligibility"] = df["Attendance"].apply(lambda x: "Eligible" if x >= 85 else "Not Eligible")

pd.set_option('display.max_columns', None)
print(df)

print()

pd.set_option('display.max_column', None)
print(df)