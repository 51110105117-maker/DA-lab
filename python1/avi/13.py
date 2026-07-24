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
df.loc[2, "Marks"] = 99         
df.iloc[4, 3] = 88 
print("─── After modify (Chirag row 2, Eshan row 4) ───")
print(df.loc[[2, 4], ["Name", "Marks"]])
print()