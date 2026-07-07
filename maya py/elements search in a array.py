n = int(input().strip())
arr = list(map(int, input().split()))
target = int(input().strip())

if target in arr:
    print("True")
else:
    print("False")
