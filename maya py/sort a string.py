s = input()

fixed = {}
chars = []

# Step 1: separate fixed and sortable characters
for i, ch in enumerate(s):
    if not ch.isalnum():
        fixed[i] = ch
    else:
        chars.append(ch)

# Step 2: sort alphanumeric characters
chars.sort()

# Step 3: rebuild string
res = []
j = 0

for i in range(len(s)):
    if i in fixed:
        res.append(fixed[i])
    else:
        res.append(chars[j])
        j += 1

print("".join(res))
