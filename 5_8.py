print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
from search_module import Sequential_Search

# Nhap danh sach tu ban phim
n = int(input("Nhap so phan tu: "))
dlist = []

for i in range(n):
    value = int(input(f"Nhap phan tu thu {i+1}: "))
    dlist.append(value)

# Nhap phan tu can tim
item = int(input("Nhap phan tu can tim: "))

# Goi ham tim kiem
result, position = Sequential_Search(dlist, item)

# In ket qua
if result:
    print(f"Tim thay {item} tai vi tri {position}")
else:
    print(f"Khong tim thay {item} trong danh sach")
