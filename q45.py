items = [1, 2, 3]
print("Original:", items)
items.append(4)
print("After append(4):", items)
items.append([5, 6])
print("After append([5, 6]):", items)
items = [1, 2, 3, 4]
items.extend([5, 6])
print("After extend([5, 6]):", items)
items.insert(0, 100)
print("After insert(0, 100):", items)
items.insert(3, 200)
print("After insert(3, 200):", items)
