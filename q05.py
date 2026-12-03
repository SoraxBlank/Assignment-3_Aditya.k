s = input("Enter a string: ")
cleaned = ""
for ch in s:
    if ch.isalnum():
        cleaned += ch.lower()
rev = ""
for ch in cleaned:
    rev = ch + rev
if cleaned == rev:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")
