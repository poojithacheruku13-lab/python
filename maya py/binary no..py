n = int(input().strip())

for i in range(2 ** n):
    print(format(i, '0' + str(n) + 'b'))
