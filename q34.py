items = [10, 20, 30, 40, 50]
print("Original list:", items)
index = int(input("Enter the index to delete: "))
if 0 <= index < len(items):
    removed = items.pop(index)
    print("Removed element:", removed)
    print("Updated list:", items)
else:
    print("Invalid index")
