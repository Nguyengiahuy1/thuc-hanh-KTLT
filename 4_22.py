print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
ketqua = []
# Duyet cac so tu 1000 den 3000 (bao gom 1000 va 3000)
for n in range(1000, 3001):
    # Chuyen so n sang chuoi de kiem tra tung chu so
    s = str(n)
    # Kiem tra tat ca chu so co phai la so chan khong
    if all(int(ch) % 2 == 0 for ch in s):
        ketqua.append(s)
# In ra ket qua, cac so cach nhau bang dau phay
print(",".join(ketqua))
