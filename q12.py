s = input("Enter a string: ")
ch = input("Enter a character: ")
first = s.find(ch)
last = s.rfind(ch)
if first == -1:
    print("Character not found")
else:
    print("First occurrence at index", first)
    print("Last occurrence at index", last)
