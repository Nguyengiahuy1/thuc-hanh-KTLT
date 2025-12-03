print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
import math
def Tinh(R):
    #kiem tra ban kinh hop le
    if R<=0:
        print("Ban kinh phai la mot gia tri lon hon 0 ")
        return
    #tinh chu vi va dien tich
    C= 2*math.pi*R
    S= math.pi*R**2
    #in ket qua
    print("Chu vi hinh tron la",C)
    print("Dien tich hinh tron la",S)
    # Nhập bán kính từ bàn phím
try:
    R= float(input("Nhập bán kính hình tròn: "))
    Tinh(R)
except ValueError:
    print("Gia tri khong hop le. Vui long nhap vao mot so thuc")
