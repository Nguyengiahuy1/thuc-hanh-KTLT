print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
n = input("Nhap cac tu tieng Anh: ")
words = n.split()
words.sort()
print("Các từ theo thứ tự từ điển:")
for word in words:
    print(word)
