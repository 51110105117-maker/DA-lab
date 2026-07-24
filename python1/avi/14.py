import pandas as pd
print("pradeep chawda - 0863cs231119")
data = {
    "Name":       ["Aarav", "Bhavna", "Chirag", "Disha", "Eshan",
                   "Fatima", "Gaurav", "Heena", "Ishaan", "Jaya"],

    "Age":        [21, 22, 20, 23, 21, 22, 24, 20, 23, 21],

    "Department": ["CSE", "AI&DS", "CSE", "ECE", "MECH",
                   "CSE", "AI&DS", "ECE", "CSE", "MECH"],

    "Marks":      [88, 91, 76, 85, 70, 93, 67, 89, 74, 95],

    "City":       ["Indore", "Bhopal", "Ujjain", "Indore", "Jabalpur",
                   "Indore", "Bhopal", "Ujjain", "Jabalpur", "Indore"]
}
df = pd.DataFrame(data)
print(df)
print()
print("─── Before modify: Chirag's Marks ───")
print(df.loc[2, "Marks"])      
df_del_row = df.drop(index=9)  
print("─── After deleting row at index 9 ───")
print(df_del_row)
print()
df_del_col = df.drop(columns=["City"])
print("─── After deleting City column ───")
print(df_del_col)
print()
df_del_multi = df.drop(index=[0, 1, 2])
print("─── After deleting rows 0, 1, 2 ───")
print(df_del_multi)
print()
df_renamed_col = df.rename(columns={
    "Name": "Student_Name",
    "Marks": "Score",
    "Department": "Dept"
})
print("─── After renaming columns ───")
print(df_renamed_col.head(3))
print()
df_renamed_idx = df.rename(index={
    0: "Row_A",
    1: "Row_B",
    2: "Row_C"
})
print("─── After renaming row indices 0,1,2 ───")
print(df_renamed_idx.head(5))
print()
print("─── Final DataFrame (original df unchanged) ───")
print(df)