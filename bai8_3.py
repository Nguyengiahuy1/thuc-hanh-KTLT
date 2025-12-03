print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("white")

colors = ["red", "green", "blue"]

for i in range(24):
    t.pencolor(colors[i % 3])   # doi mau theo chu ki
    t.circle(100)
    t.left(15)   #xoay 15 do de tao vong tron tiep theo
turtle.done()
