numbers = [1, 2, 3]
print("Original list:", numbers)
for i in range(5):
    value = int(input(f"Enter element {i + 1}: "))
    numbers.append(value)
print("Updated list:", numbers)
