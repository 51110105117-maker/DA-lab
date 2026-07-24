# Name: pradeep chawda
# Roll No: 0863CS231119

import matplotlib.pyplot as plt

country = ['i', 'n', 'd', 'i', 'a', 'c']
silver = [10, 20, 50, 40, 50, 30]

plt.xlabel("country")
plt.ylabel("medals")
plt.title('olympics')

plt.pie(
    silver,
    labels=country,
    autopct="%4.2f%%",
    explode=[0, 0, 0, 0.03, 0, 0.04]
)

# extra example
# plt.pie(data1, labels=data2, autopct="%1.2f%%",
#         explode=[0.1, 0, 0, 0, 0, 0])

# here autopct is used to give slice value in %
# example 4.2f means total 4 digits and 2 digits after decimal
# explode is used to separate (slice) the part

plt.legend()

plt.savefig('pie_plot.pdf')
plt.show()