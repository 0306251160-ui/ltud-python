try:
    tuoi = int(input())

    if tuoi < 0:
        print("Tuổi không hợp lệ")
    else:
        print("Chào bạn, bạn", tuoi, "tuổi!")

except ValueError:
    print("Cần nhập số nguyên")