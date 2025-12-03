print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
s = input("Nhap mot cau: ")
chu_cai = 0
chu_so = 0
for char in s:
    if char.isalpha():
        chu_cai += 1
    elif char.isdigit():
        chu_so += 1
print("So chu cai la:", chu_cai)
print("So chu so la:", chu_so)
