from turtle import Turtle

class Chicken(Turtle):
    def __init__(self):
        super().__init__()
        self.set()
    
    def set(self):
        self.penup()
        self.shape('turtle')
        self.color('white')
        self.setheading(90)
        self.setposition(0, -280)

    def move_forward(self):
        self.forward(10)
    
    def move_backward(self):
        self.backward(10)

    def move_left(self):
        self.goto(self.xcor() - 20, self.ycor())
    
    def move_right(self):
        self.goto(self.xcor() + 20, self.ycor())

    def death(self):
        self.color('red')
        self.stamp()
        