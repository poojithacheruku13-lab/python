from itertools import combinations

n, x = map(int, input().split())
cows = list(map(int, input().split()))

prices = [i + 1 for i in range(10)]

max_white = 0

for r in range(11):
    for comb in combinations(range(10), r):
        cost = sum(prices[i] for i in comb)
        if cost <= n:
            white = sum(1 for i in comb if cows[i] == 0)
            max_white = max(max_white, white)

if max_white >= x:
    print("Happy")
else:
    print("Sad")
