n = int(input().strip())
arr = list(map(int, input().split()))

even_sum = 0
odd_sum = 0

for num in arr:
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num

print(abs(even_sum - odd_sum))
