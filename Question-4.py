def remove(string):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(string)):
        if i != n:
            a += string[i]
    return a


text = input("Enter a string: ")
result = remove(text)
print("Modified string:", result)
