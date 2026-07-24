print("Name: pradeep chawda")
print("Roll No: 0863CS231119")


# Read CSV file using generator
def read_csv(filename):
    with open(filename, 'r') as f:
        next(f)  # Skip header
        for line in f:
            yield line.strip().split(', ')


# Filter data
def filter_data(data):
    for row in data:
        n, g, dept, sal = row
        if float(sal) > 28000:
            yield row


# Update data (10% salary increment)
def update_data(data):
    for row in data:
        n, g, dept, sal = row

        # Salary increase by 10%
        new_sal = float(sal) * 1.10

        yield [n, g, dept, new_sal]


# Display data
def display(data):
    print('-' * 20)
    for row in data:
        print(row)


# Pipeline execution
print("Filtered Data (>28000):")
display(filter_data(read_csv('learn.csv')))

print("\nOriginal Data:")
display(read_csv('learn.csv'))

print("\nUpdated Data (10% increment):")
display(update_data(read_csv('learn.csv')))