
list1 = [5, 10, 15, 20, 25, 50, 20]

# Find the index of the first occurrence of 20
try:
    index_of_20 = list1.index(20)
    # Replace the first occurrence with 200
    list1[index_of_20] = 200
except ValueError:
    print("20 not found in the list.")

print(list1)
