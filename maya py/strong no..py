# Precompute factorials for digits 0–9
fact = [1] * 10
for i in range(2, 10):
    fact[i] = fact[i - 1] * i

t = int(input().strip())

for _ in range(t):
    n = int(input().strip())
    temp = n
    s = 0

    while temp > 0:
        digit = temp % 10
        s += fact[digit]
        temp //= 10

    if s == n:
        print("Strong")
    else:
        print("Not Strong")
