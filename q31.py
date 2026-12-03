numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)
pos = int(input("Enter position (index): "))
value = int(input("Enter value to insert: "))
numbers.insert(pos, value)
print("Updated list:", numbers)
