
sample_list = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

# Create a new list to store the elements after removal
new_list = [item for index, item in enumerate(sample_list) if index not in (0, 4, 5)]

print(new_list)
