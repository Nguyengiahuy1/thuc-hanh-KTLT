print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
def benefit(t,n,k):
    rate= t/100
    # cong thuc tinh tien sau k thang theo lai suat kep
    # goi m la so tien nhan duoc sau k thang
    m = n * (1 + rate) ** k
    return m
t= float(input("nhap lai suat tiet kiem: "))
n= float(input("nhap so von ban dau: "))
k= int(input("so thang gui: "))
# in ket qua
m=benefit(t,n,k)
print("so tien nhan duoc sau",k,"thang la: ",m)
    

