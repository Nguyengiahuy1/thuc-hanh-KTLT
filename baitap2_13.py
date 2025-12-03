print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
import math
a=int(input("nhap a--->"))
b=int(input("nhap b--->"))
c=int(input("nhap c--->"))
if a==0:
    if b==0:
        if c==0:
            print ("phuowng trinh co vo so nghiem")
        else:
            print ("phuong trinh vo nghiem")
    else:
            x=-c/b
            print ("phuong trinh co nghiem duy nhat: x=",x)
else:
        delta=b**2-4*a*c
        if delta<0:
            print ("phuong trinh vo nghiem")
        elif delta==0:
            x=-b/2*a
            print ("phuong trinh co nghiem kep x=",x)
        else:
            x1=(-b+math.sqrt(delta))/(2*a)
            x2=(-b-math.sqrt(delta))/(2*a)
            print ("phuong trinh co 2 nghiem phan biet")
            print("x1=",x1)
            print("x2=",x2)
