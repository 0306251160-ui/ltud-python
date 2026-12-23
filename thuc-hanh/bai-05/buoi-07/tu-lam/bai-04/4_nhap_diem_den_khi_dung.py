dem = 0
tong = 0

while True:
    diem = float(input())

    if diem == -1:
        break

    if 0 <= diem <= 10:
        dem = dem + 1
        tong = tong + diem

print(dem)

if dem == 0:
    print("Khong co")
else:
    print(f"{tong / dem:.2f}")