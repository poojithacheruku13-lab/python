
moves = input().strip()

left = moves.count('L')
right = moves.count('R')
up = moves.count('U')
down = moves.count('D')

if left == right and up == down:
    print(True)
else:
    print(False)
