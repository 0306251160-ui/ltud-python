n = int(input())
dem = 0

if n == 0:
    dem = 1
else:
    while n > 0:
        n = n // 10
        dem = dem + 1

print(dem)