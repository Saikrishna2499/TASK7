
    
l1 = [10, 20, 30, 40, 50]
l2 = [60, 70, 80, 60]


# x in l1
print(f"Is 30 in l1? {30 in l1}")

# x not in l2
print(f"Is 90 not in l2? {90 not in l2}")

# l1 + l2
l3 = l1 + l2
print(f"Concatenated list (l1 + l2): {l3}")

# l1 * 2 (changed from 5 to 2 for brevity)
l4 = l1 * 2
print(f"Repeated list (l1 * 2): {l4}")

# l1[i]
print(f"Item at index 2 in l1: {l1[2]}")

# l1[i:j]
print(f"Slice l1[0:2]: {l1[0:2]}")

# l1[i:j:k]
print(f"Slice l1[0:4:2]: {l1[0:4:2]}")

# len(l1)
print(f"Length of l1: {len(l1)}")

# l2.count(60)
print(f"Count of 60 in l2: {l2.count(60)}")

# l1.index(30)
print(f"Index of 30 in l1: {l1.index(30)}")

# l1.index(30, 2, 5)
print(f"Index of 30 in l1 from index 2 to 5: {l1.index(30, 2, 5)}")

# min(l1)
print(f"Minimum value in l1: {min(l1)}")

# max(l1)
print(f"Maximum value in l1: {max(l1)}")

# l1.append(100)
l1.append(100)
print(f"l1 after appending 100: {l1})")