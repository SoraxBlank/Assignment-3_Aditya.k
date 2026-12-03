items = [10, 20, 30, 40, 50]
print("Original list:", items)
value = int(input("Enter the element to remove: "))
if value in items:
    items.remove(value)
    print("Updated list:", items)
else:
    print("Element not found in the list")
