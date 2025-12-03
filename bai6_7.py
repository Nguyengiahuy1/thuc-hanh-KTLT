print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
class Circle:
    # Ham khoi tao voi tham so ban kinh
    def __init__(self, radius):
        self.radius = radius
    # Tinh dien tich hinh tron
    def area(self):
        return 3.14159 * self.radius * self.radius
    # Tinh chu vi hinh tron
    def perimeter(self):
        return 2 * 3.14159 * self.radius

# Vi du su dung class Circle
c = Circle(5)  # Tao doi tuong hinh tron ban kinh 5
print(c.area())      
print(c.perimeter())  
