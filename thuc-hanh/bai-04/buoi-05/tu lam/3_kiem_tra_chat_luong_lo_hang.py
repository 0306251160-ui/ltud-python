def phan_tich_lo_hang(tong_so, so_loi):
    so_dat = tong_so - so_loi
    ty_le = so_loi / tong_so * 100

    dat_yeu_cau = ty_le <= 5

    return so_dat, ty_le, dat_yeu_cau


tong = int(input())
loi = int(input())

so_dat, ty_le, ket_qua = phan_tich_lo_hang(tong, loi)

print(so_dat)
print(f"{ty_le:.2f}%")

if ket_qua:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")