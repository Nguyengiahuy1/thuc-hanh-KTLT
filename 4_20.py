print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
n = int(input("Nhap n: "))
# Tao danh sach chua tam giac Pascal
tam_giac = []
for i in range(n):
    hang = [1] * (i + 1)  # Tao hang toan so 1
    for j in range(1, i):
        hang[j] = tam_giac[i - 1][j - 1] + tam_giac[i - 1][j]
    tam_giac.append(hang)
print("Tam giac Pascal voi", n, "dong:")
for hang in tam_giac:
    print(*hang)
    #(*) cach nhau bang dau cach
