import pandas as pd
date = {
    "Name":["Arav","Bhavna","Chirag","Disha","Eshan",
            "Fatima","Gaurav","Heena","Ishaaan","Jaya"],
    "Age":[21,22,20,23,21,None,24,20,23,21],    
    "Department":["CSE","AI&DS","CSE","ECE","MECH",
                  "CSE","AI&DS","CSE","ECE","MECH"] ,  
    "Marks":[64,34,54,76,97,35,45,65,98,44] ,
    "City":["Indore" , "Bhopal" , None , "Indore","Jabalpur",
            "Indore" , "Bhopal" ,"Ujjain" , "Indore","Jabalpur"]              
}
df = pd.DataFrame(data)
pd.set_option('display.max_columns',None)

pivot = pd.pivot_table(df , values="Marks",
                       index="Depaertment",
                       aggfunc=["sum","mean","median"])
print(pivot)