text = input()
longest = ""
for word in text.split():
    if len(word) > len(longest):
        longest = word
print(longest)
