
s = input().strip()
words = s.split()

vowels = set("aeiou")

result = []

for word in words:
    consonants = sorted([ch for ch in word if ch.lower() not in vowels])
    
    res = []
    j = 0
    
    for ch in word:
        if ch.lower() in vowels:
            res.append(ch)
        else:
            res.append(consonants[j])
            j += 1
    
    result.append("".join(res))

print(" ".join(result))
