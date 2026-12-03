original = [1, 2, 3]
assigned = original
copied = original.copy()
print("Same object as original (assignment)?", assigned is original)
print("Same object as original (copy)?", copied is original)
original.append(4)
print("Original:", original)
print("Assigned:", assigned)
print("Copied:", copied)
