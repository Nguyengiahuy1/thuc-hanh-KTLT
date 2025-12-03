print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
tong_tien = 0

while True:
    dong = input("Nhap giao dich (D/W so_tien), hoac nhan Enter de ket thuc: ")
    if not dong:
        break
    loai, so_tien = dong.split()
    so_tien = int(so_tien)
    if loai == 'D':
        tong_tien += so_tien
    elif loai == 'W':
        tong_tien -= so_tien

print(tong_tien)
