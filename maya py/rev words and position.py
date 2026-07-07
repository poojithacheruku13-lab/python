s = input().strip()

words = s.split()

# Reverse each word
words = [word[::-1] for word in words]

# Reverse the order of words
words.reverse()

print(" ".join(words))
