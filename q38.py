numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
result = []
for n in numbers:
    if n not in result:
        result.append(n)
print("Original list:", numbers)
print("List without duplicates:", result)
