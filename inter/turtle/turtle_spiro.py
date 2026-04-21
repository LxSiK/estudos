import turtle
import random

t = turtle
t.speed(0)
t.colormode(255)
angle = 0


def colours():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)


for circle in range(36):
    t.color(colours())
    for _ in range(350):
        t.setheading(angle)
        t.forward(2)
        angle += 1

    t.forward(25)