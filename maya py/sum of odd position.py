n = int(input().strip())
arr = list(map(int, input().split()))

total = 0

for i in range(n):
    if i % 2 == 1:
        total += arr[i]

print(total)
