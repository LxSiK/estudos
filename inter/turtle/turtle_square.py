from turtle import Turtle, Screen

gui = Turtle()
gui.speed('slowest')
gui.home()

def square():
    for i in range (4):
        gui.forward(300)
        gui.right(90)

square()