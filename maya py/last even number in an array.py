import sys

data = list(map(int, sys.stdin.read().strip().split()))

n = data[0]
arr = data[1:]

last_even = None

for num in arr:
    if num % 2 == 0:
        last_even = num

print(last_even)
