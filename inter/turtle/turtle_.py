import turtle

turtle = turtle.Turtle()
screen = turtle.Screen()

turtle.shape('turtle')
turtle.color('#5F9EA0')
turtle.shapesize(3,3,8)

def turn_left():
    turtle.color('light green')
    turtle.left(10)

def turn_right():
    turtle.color('light blue')
    turtle.right(10)

screen.onkeypress(turn_left, 'Left')
screen.onkeypress(turn_right, 'Right')
screen.listen()

while True:
    turtle.forward(1)
    screen.update()

