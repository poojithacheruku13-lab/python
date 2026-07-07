s = input().strip()

vowels = set("aeiou")
count = 0

for ch in s:
    if ch.lower() in vowels:
        count += 1

print(count)
