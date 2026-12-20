from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

diem1 = float(input())
diem2 = float(input())
diem3 = float(input())

dtb = tinh_trung_binh(diem1, diem2, diem3)
loai = xep_loai(dtb)

print(f"{dtb:.2f}")
print(loai)