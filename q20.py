name = "Rahul"
age = 20
marks = 88.5678
print("Name: {}, Age: {}".format(name, age))
print("Name: {0}, Age: {1}, Name again: {0}".format(name, age))
print("Name: {n}, Marks: {m:.2f}".format(n=name, m=marks))
print(f"Name: {name}, Age: {age}")
print(f"Marks: {marks:.2f}")
print(f"Next year age: {age + 1}")
print(f"{name:>10}|{age:^6}|{marks:<10.1f}|")
