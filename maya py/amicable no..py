def sum_of_divisors(x):
    s = 1 if x > 1 else 0
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            s += i
            if i != x // i:
                s += x // i
    return s

n = int(input().strip())
m = int(input().strip())

if sum_of_divisors(n) == m and sum_of_divisors(m) == n:
    print("Amicable")
else:
    print("Not Amicable")
