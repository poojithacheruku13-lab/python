import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

n1 = int(input().strip())
n2 = int(input().strip())

total = n1 + n2
x = 1

while True:
    if is_prime(total + x):
        print(x)
        break
    x += 1
