n = int(input().strip())

if n % 2 == 1:
    print("weird")
else:
    if 2 <= n <= 5:
        print("not weird")
    elif 6 <= n <= 20:
        print("weird")
    else:
        print("not weird")
