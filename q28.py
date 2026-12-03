numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
largest = numbers[0]
smallest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
    if n < smallest:
        smallest = n
print("Largest =", largest)
print("Smallest =", smallest)
