s = input().strip()

vowels = set("aeiou")
present = set()

for ch in s:
    if ch in vowels:
        present.add(ch)

missing = sorted(vowels - present)

if len(missing) == 0:
    print(0)
else:
    print(" ".join(missing))
