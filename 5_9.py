print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
from search1_module import binary_search

# Nhap danh sach
n = int(input("Nhap so phan tu: "))
lst = []

for i in range(n):
    x = int(input(f"Nhap phan tu thu {i+1}: "))
    lst.append(x)

# Sap xep truoc khi tim kiem nhi phan
lst.sort()

# Nhap gia tri can tim
value = int(input("Nhap gia tri can tim: "))

# Goi ham tim kiem
result = binary_search(lst, value)

if result:
    print("True", value)
else:
    print("False", value)
