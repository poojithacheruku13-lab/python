s = input().strip()

lower_vowels = set("aeiou")
upper_vowels = set("AEIOU")

present_lower = set()
present_upper = set()

for ch in s:
    if ch in lower_vowels:
        present_lower.add(ch)
    if ch in upper_vowels:
        present_upper.add(ch)

if present_lower == lower_vowels or present_upper == upper_vowels:
    print(True)
else:
    print(False)
