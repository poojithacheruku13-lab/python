
s = input().strip()
words = s.split()

count = 0

for word in words:
    word = word.lower()
    if word == word[::-1]:
        count += 1

print(count)
