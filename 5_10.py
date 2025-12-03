print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
from sort1_module import bubbleSort

# Nhap danh sach
n = int(input("Nhap so phan tu: "))
nlist = []

for i in range(n):
    x = int(input(f"Nhap phan tu thu {i+1}: "))
    nlist.append(x)

print("Danh sach truoc khi sap xep:", nlist)

# Goi ham bubble sort
sorted_list = bubbleSort(nlist)

print("Danh sach sau khi sap xep:", sorted_list)

