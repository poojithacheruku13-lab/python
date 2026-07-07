seconds = int(input())

hours = seconds // 3600
seconds = seconds % 3600

minutes = seconds // 60
seconds = seconds % 60

print(f"H:M:S-{hours}:{minutes}:{seconds}")
