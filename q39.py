a = [1, 2, 3]
b = [4, 5, 6]
print("List 1:", a)
print("List 2:", b)
print("Merged using +:", a + b)
merged = a.copy()
merged.extend(b)
print("Merged using extend():", merged)
print("Merged using unpacking:", [*a, *b])
