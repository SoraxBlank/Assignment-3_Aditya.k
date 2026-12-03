s = input("Enter a string: ")
start = input("Enter starting character: ")
end = input("Enter ending character: ")
if s.startswith(start) and s.endswith(end):
    print("String starts with", start, "and ends with", end)
else:
    print("Condition not satisfied")
