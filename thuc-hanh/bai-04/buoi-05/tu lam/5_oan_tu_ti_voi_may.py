import random

def may_chon():
    return random.choice(["keo", "bua", "bao"])


def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif (nguoi == "keo" and may == "bao") or \
         (nguoi == "bua" and may == "keo") or \
         (nguoi == "bao" and may == "bua"):
        return "Thắng"
    else:
        return "Thua"


nguoi = input().lower()

if nguoi not in ["keo", "bua", "bao"]:
    print("Không hợp lệ")
else:
    may = may_chon()

    print("Máy chọn:", may)
    print(xac_dinh_ket_qua(nguoi, may))