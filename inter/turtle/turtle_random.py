import turtle
import random

t = turtle

speed = 1
size = 1
angles = [90, 180, 270, 360]
t.colormode(255)

def random_colour():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

for _ in range(500):
    t.speed(speed)
    t.pensize(size)
    t.left(random.choice(angles))
    t.color(random_colour())
    t.forward(25)
    speed += 0.1
    size += 0.1