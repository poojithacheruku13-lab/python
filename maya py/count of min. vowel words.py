s = input().strip()
words = s.split()

vowels = set("aeiou")

vowel_counts = []

for word in words:
    count = 0
    for ch in word.lower():
        if ch in vowels:
            count += 1
    vowel_counts.append(count)

min_vowels = min(vowel_counts)

print(vowel_counts.count(min_vowels))
