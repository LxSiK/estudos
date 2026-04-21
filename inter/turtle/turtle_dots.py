import turtle as t
import colorgram
import random

colours = colorgram.extract('image.jpg', 6)
t.colormode(255)
t.bgcolor('black')
t.speed(0)
t.hideturtle()

def position():
    x = random.randint(-8,8) * 50
    y = random.randint(-6, 6) * 50
    return (x, y)

def colour():
    random_colour = random.choice(colours)
    rgb = (random_colour.rgb.r, random_colour.rgb.g, random_colour.rgb.b)
    return rgb

for line in range(500):
    t.setposition(position())
    t.color(colour())
    t.dot(25)

t.exitonclick()