def is_special(ch):
    return not (ch.isalpha() or ch.isdigit())

n = int(input().strip())
s = input().strip()

count = 0

for i in range(1, n - 1):
    if s[i].isalpha():
        if is_special(s[i - 1]) and is_special(s[i + 1]):
            count += 1

print(count)
