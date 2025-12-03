print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
n = int(input("Nhap so n: "))
print("Cac so nho hon", n, "co tong cac uoc lon hon chinh no la:")
for i in range(1, n):
    tong_uoc = 0
    for j in range(1, i):
        if i % j == 0:
            tong_uoc += j
    # Kiem tra dieu kien tong uoc > chinh no
    if tong_uoc > i:
        print(i)
