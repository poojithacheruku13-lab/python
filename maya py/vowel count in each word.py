s = input().strip()
words = s.split()

vowels = set("aeiou")

for word in words:
    count = 0
    for ch in word.lower():
        if ch in vowels:
            count += 1
    print(count, end=" ")
