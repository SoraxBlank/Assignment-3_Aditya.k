t = (10, 20, 30, 40)
print("Original tuple:", t)
try:
    t[1] = 99
except TypeError as e:
    print("Error:", e)
new_t = t[:1] + (99,) + t[2:]
print("Modified tuple:", new_t)
new_t = new_t + (50, 60)
print("After adding elements:", new_t)
print("Original is unchanged:", t)
