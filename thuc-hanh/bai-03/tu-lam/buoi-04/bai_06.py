try:
    a = float(input())
    b = float(input())
    c = float(input())

    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        print("Không hợp lệ")
    elif a == b == c:
        print("Đều")
    elif (abs(a**2 + b**2 - c**2) < 0.0001 or
          abs(a**2 + c**2 - b**2) < 0.0001 or
          abs(b**2 + c**2 - a**2) < 0.0001):

        if a == b or b == c or a == c:
            print("Vuông cân")
        else:
            print("Vuông")
    elif a == b or b == c or a == c:
        print("Cân")
    else:
        print("Thường")

except ValueError:
    print("Cần nhập số")