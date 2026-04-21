from turtle import Turtle
import random

t = Turtle()
t.speed(1)
t.position()
x = 3
colors = ['black', 'blue']

def intro():
    t.penup()
    t.goto(-75,300)
    t.pendown()

intro()

for poly in range(10):
    t.color(random.choice(colors))
    for _ in range(x):
        t.forward(150)
        t.right(360 / x)
    x += 1