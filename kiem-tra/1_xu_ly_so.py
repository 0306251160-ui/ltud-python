def dao_nguoc(n):
    tram=n//100
    chuc=(n//10)%10
    donvi=n%10
    return donvi*100+chuc*10+tram
def tinh_tong(n):
    tram=n//100
    chuc=(n//10)%10
    donvi=n%10
    return tram+chuc+donvi
def doi_xung(n):
    return n==dao_nguoc(n)
def armstrong(n):
    tram=n//100
    chuc=(n//10)%10
    donvi=n%10
    tong=tram**3+chuc**3+donvi**3
    return n==tong
def main():
    try:
        n=int(input("nhap mot so nguyen duong n co dung ba chu so: "))
        if n<100 or n>999:
            print("du lieu khong hop le")
            return
    except ValueError:
        print("du lieu khong hop le")
        return
    print(dao_nguoc(n))
    print(tinh_tong(n))
    print(doi_xung(n))
    print(armstrong(n))
if __name__=="__main__":
    main()

