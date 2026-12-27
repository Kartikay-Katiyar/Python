import turtle
import math

print("HEART CODE STARTED")

screen = turtle.Screen()
screen.setup(700, 700)
screen.bgcolor("black")
screen.title("My Neon Heart")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

colors = ["cyan", "blue", "magenta", "hotpink"]

for i in range(360):
    a = math.radians(i)

    x = 16 * math.sin(a)**3
    y = (13 * math.cos(a)
         - 5 * math.cos(2*a)
         - 2 * math.cos(3*a)
        - math.cos(4*a))

    t.goto(x * 18, y * 18)
    t.dot(7, colors[i % 4])

screen.update()
turtle.done()