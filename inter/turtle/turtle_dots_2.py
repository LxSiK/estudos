import turtle as t
import colorgram
import random

colours = colorgram.extract('image.jpg', 6)
t.colormode(255)
t.bgcolor('black')
t.penup()
t.hideturtle()


list_of_positions = []

def position(list_of_positions):
    while True:
        x = random.randint(-8,8) * 50
        y = random.randint(-6, 6) * 50
        if (x, y) not in list_of_positions:
            list_of_positions += [(x,y)]
            return (x, y)

def colour():
    random_colour = random.choice(colours)
    rgb = (random_colour.rgb.r, random_colour.rgb.g, random_colour.rgb.b)
    return rgb

for line in range(221):
    t.setposition(position(list_of_positions))
    t.dot(25, colour())

t.exitonclick()