
s = input().rstrip("\n")
ch = input().strip()

if ch in s:
    print("True")
    print(s.index(ch))
else:
    print("False")
