# Strings-Palindrome Check in Python (Without Built-in Functions)

## 🎯 Aim
To write a Python program to check whether the string `"google"` is a **palindrome** or not, without using built-in palindrome checking functions.

## 🧠 Algorithm
1. Assign the string `"google"` to a variable.
2. Reverse the string manually using slicing (`[::-1]`).
3. Compare the original string with the reversed string.
   - If they are equal, print that the string is a palindrome.
   - Otherwise, print that it is not a palindrome.
4. Execute the program.

## 🧾 Program

Source file: [Question-3.py](Question-3.py)

```python
s = "google"
rev = s[::-1]

print("String:", s)
print("Reversed:", rev)

if s == rev:
    print(f'"{s}" is a palindrome')
else:
    print(f'"{s}" is not a palindrome')
```

## Output

![Question-3 Output](screenshots/Question-3.png)

## Result

Thus, the Python program to check whether `"google"` is a palindrome using string slicing was executed and verified successfully.
