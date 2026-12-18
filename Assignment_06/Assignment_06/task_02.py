text = input()
count = 0
for char in text.lower():
    if "a" <= char <= "z" and char not in "aeiou":
        count += 1
print("Consonants =", count)
