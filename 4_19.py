print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
def songuyento(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
# Tao danh sach cac so nguyen to nho hon 1000000
prime_list = [i for i in range(2,1000000) if songuyento(i)]
# Chuyen danh sach thanh tuple
P = tuple(prime_list)
# In ra ket qua
print("Tong so luong so nguyen to nho hon 1 trieu la:", len(P))
print("Mot vai so dau tien trong P:", P[:20])
