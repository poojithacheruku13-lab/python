P = int(input())
R = int(input())
T = int(input())

amount = P * (1 + R/100) ** T
CI = amount - P

print(f"{CI:.2f}")
