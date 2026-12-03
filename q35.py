numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Original list:", numbers)
print("Ascending order:", sorted(numbers))
print("Descending order:", sorted(numbers, reverse=True))
numbers.sort()
print("After sort():", numbers)
numbers.sort(reverse=True)
print("After sort(reverse=True):", numbers)
