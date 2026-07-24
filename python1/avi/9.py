import pandas as pd
print( "Pradeep chawda - 08663cs231119")
df = pd.DataFrame({
    "A" : [1, 2, 3, 4],
    "B" : [4, 5, 6, None]
})
df["Sum"] = df["A"] + df["B"] 
df["Check"] = df["A"] > 1  
print(df)