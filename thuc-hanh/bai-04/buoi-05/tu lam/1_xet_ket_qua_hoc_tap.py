def tinh_diem_trung_binh(diem_1, diem_2, diem_3):
    return (diem_1 + diem_2 + diem_3) / 3


def du_dieu_kien(diem_1, diem_2, diem_3):
    tb = tinh_diem_trung_binh(diem_1, diem_2, diem_3)

    if tb >= 5 and diem_1 >= 3 and diem_2 >= 3 and diem_3 >= 3:
        return True
    else:
        return False


d1 = float(input())
d2 = float(input())
d3 = float(input())

tb = tinh_diem_trung_binh(d1, d2, d3)

print(f"{tb:.2f}")

if du_dieu_kien(d1, d2, d3):
    print("Đạt")
else:
    print("Chưa đạt")