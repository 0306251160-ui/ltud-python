thanh_vien = input()
da_tra_phi = input()
quan_tri_vien = input()

if (thanh_vien not in ["True", "False"] or
    da_tra_phi not in ["True", "False"] or
    quan_tri_vien not in ["True", "False"]):

    print("Dữ liệu không hợp lệ")

else:
    if (thanh_vien == "True" and da_tra_phi == "True") or quan_tri_vien == "True":
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")