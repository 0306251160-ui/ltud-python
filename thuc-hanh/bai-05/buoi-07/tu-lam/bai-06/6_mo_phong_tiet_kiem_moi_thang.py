muc_tieu = int(input())
tien_gui = int(input())

thang = 0
tong_tien = 0

while tong_tien < muc_tieu:
    tong_tien = tong_tien + tien_gui
    thang = thang + 1

print(thang)
print(tong_tien)