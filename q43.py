items = [10, 20, 30, 40, 50]
print("List:", items)
value = int(input("Enter the element to search: "))
if value in items:
    print("Index of", value, "is", items.index(value))
else:
    print("Element not found")
