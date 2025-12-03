print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
nums = input("Nhap cac so, ngan cach boi dau phay: ")
le = [int(x) for x in nums.split(",") if int(x) % 2 != 0]
print(",".join(str(x) for x in le))
