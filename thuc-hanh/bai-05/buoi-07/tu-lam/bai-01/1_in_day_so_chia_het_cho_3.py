n = int(input())
co = False

for i in range(3, n + 1, 3):
    print(i, end=" ")
    co = True

if not co:
    print("Khong co")