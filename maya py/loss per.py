CP, SP = map(int, input().split())

loss = CP - SP
loss_percent = (loss / CP) * 100

print(f"{loss_percent:.2f}")
