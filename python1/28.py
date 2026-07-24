print('pradeep chawda')
print('Roll No: 0863CS231119')
import matplotlib.pyplot as plt
import numpy as np

# x-axis values
country = ['i', 'n', 'd', 'i', 'a', 'c']

# y-axis values
silver = [10, 20, 50, 40, 50, 30]
gold = [20, 10, 60, 40, 50, 55]

# Labels and title
plt.xlabel("country")
plt.ylabel("medals")
plt.title("olympics")

# Create positions for bars
size = np.arange(len(country))

# Plot bars
plt.bar(size, gold, width=0.25, label='gold')
plt.bar(size + 0.25, silver, width=0.25, label='silver')

# Shift the x-coordinate by 0.25 to avoid overlap

'''
General Syntax:

plt.bar(x, y,
        width=value,
        label='give name')

Here we need to shift the x-coordinate so that
the bars do not overlap.
So, we create a series of integer positions
and shift the coordinate.
'''

# Set x-axis labels
plt.xticks(size + 0.125, country)

# Show legend
plt.legend()

# Save graph as PDF
plt.savefig('bar_plot.pdf')

# Display graph
plt.show()