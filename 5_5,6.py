print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
from module_sort import find_min_max
n = int(input("Nhap so luong phan tu: "))
lst = []
for i in range(n):
    lst.append(int(input(f"Nhap phan tu thu {i+1}: ")))

min_val, max_val = find_min_max(lst)
print("Phan tu nho nhat:", min_val)
print("Phan tu lon nhat:", max_val)
