print('pradeep chawda')
print('Roll No: 0863CS231119')
import matplotlib.pyplot as plt
import seaborn as s

# x-axis values
week = [1, 2, 3, 4, 5, 6]

# y-axis values
silver = [10, 20, 50, 40, 50, 30]
gold = [20, 10, 60, 40, 50, 55]

# Labels and title
plt.xlabel("weeks")
plt.ylabel("price")
plt.title("gold silver rate")

# Scatter plot
plt.scatter(week, gold, marker='+', label='gold')
plt.scatter(week, silver, marker='o', label='silver')

'''
General Syntax:

plt.scatter(x, y,
            marker='o',
            label='give name')

Marker types can be: x, o, +
'''

# Show legend
plt.legend()

# Save graph as PDF
plt.savefig('line_plot.pdf')

# Display graph
plt.show()