s = "google"
rev = s[::-1]

print("String:", s)
print("Reversed:", rev)

if s == rev:
    print(f'"{s}" is a palindrome')
else:
    print(f'"{s}" is not a palindrome')
