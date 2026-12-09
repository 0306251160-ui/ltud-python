
tien_hang = int(input("Nhập tiền hàng: "))

phi_giao_hang = 0 if tien_hang >= 200000 else 15000

tong_tien = tien_hang + phi_giao_hang

print("Phí giao hàng:", phi_giao_hang)
print("Tổng tiền phải trả:", tong_tien)
