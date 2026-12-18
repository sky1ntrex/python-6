text = input()
result = ""
for char in text:
    if not char.isdigit():
        result += char
print(result)
