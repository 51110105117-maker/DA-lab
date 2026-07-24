print('pradeep chawda')
print('Roll No: 0863CS231119')
import matplotlib.pyplot as plt
import seaborn as s

week = [1, 2, 3, 4, 5, 6]

silver = [10, 20, 50, 40, 50, 30]
gold = [20, 10, 60, 40, 50, 55]

plt.xlabel('weeks')
plt.ylabel('price')
plt.title('Gold Silver Rate')

plt.plot(week, gold, label='gold')
plt.plot(week, silver, label='silver')

'''
General Syntax:

plt.plot(x, y,
         color='color_code',
         linewidth=value,
         linestyle='dashed',
         marker='x',
         label='give name')

Line styles: dotted, solid, dashed, dashdot
Marker types: x, o, +
'''
plt.legend()
plt.savefig('line_plot.pdf')
plt.show()