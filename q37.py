numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
unique = list(set(numbers))
if len(unique) < 2:
    print("Not enough distinct elements")
else:
    largest = max(unique)
    unique.remove(largest)
    print("Second largest =", max(unique))
