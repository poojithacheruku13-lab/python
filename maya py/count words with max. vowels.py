s = input().strip()
words = s.split()

vowels = set("aeiou")

counts = []

for word in words:
    cnt = 0
    for ch in word.lower():
        if ch in vowels:
            cnt += 1
    counts.append(cnt)

max_vowels = max(counts)

print(counts.count(max_vowels))
