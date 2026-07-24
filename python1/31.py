print('pradeep chawda')
print('Roll No: 0863CS231119')
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("student_data.csv")

plt.figure(figsize=(10, 4))

# Bar Chart
plt.subplot(1, 2, 1)
plt.bar(df['Name'], df['Score'])
plt.title("Student Scores")
plt.xticks(rotation=45)

# Pie Chart
plt.subplot(1, 2, 2)
city_count = df['City'].value_counts()
plt.pie(city_count, labels=city_count.index, autopct="%1.1f%%")
plt.title("Students by City")

plt.tight_layout()
plt.show()