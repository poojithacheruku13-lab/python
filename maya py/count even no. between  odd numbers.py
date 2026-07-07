n = int(input().strip())
arr = list(map(int, input().split()))

count = 0

for i in range(1, n - 1):
    if (arr[i - 1] % 2 == 0 and arr[i + 1] % 2 != 0) or \
       (arr[i - 1] % 2 != 0 and arr[i + 1] % 2 == 0):
        count += 1

print(count)
