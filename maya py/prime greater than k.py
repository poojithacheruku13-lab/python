import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

n = int(input().strip())
arr = list(map(int, input().split()))
k = int(input().strip())

count = 0

for num in arr:
    if num >= k and is_prime(num):
        count += 1

print(count)
