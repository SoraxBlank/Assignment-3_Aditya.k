numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
target = int(input("Enter the element to count: "))
print(target, "appears", numbers.count(target), "time(s)")
