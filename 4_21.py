print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
s = input("Nhap chuoi cac so nhi phan 4 chu so, cach nhau bang dau phay: ")

# Tach chuoi thanh danh sach cac so
ds = s.split(",")
# Tao danh sach chua cac so chia het cho 5
chia_het_5 = []
for so_nhi_phan in ds:
    # Chuyen tu nhi phan sang thap phan
    thap_phan = int(so_nhi_phan, 2)
    # Kiem tra chia het cho 5
    if thap_phan % 5 == 0:
        chia_het_5.append(so_nhi_phan)

# In ra ket qua, cac so cach nhau bang dau phay
print(",".join(chia_het_5))
