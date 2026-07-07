s = input().strip()
words = s.split()

result = []

for word in words:
    fixed = {}
    chars = []

    # separate fixed and sortable characters
    for i, ch in enumerate(word):
        if not ch.isalnum():
            fixed[i] = ch
        else:
            chars.append(ch)

    # sort alphanumeric characters
    chars.sort()

    # rebuild word
    res = []
    j = 0

    for i in range(len(word)):
        if i in fixed:
            res.append(fixed[i])
        else:
            res.append(chars[j])
            j += 1

    result.append("".join(res))

print(" ".join(result))
