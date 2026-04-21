from turtle import Turtle
import random

STARTING_HEADING = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 110, 115, 120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170, 175, 180, 185, 190, 195, 200, 205, 210, 215, 220, 225, 230, 235, 240, 245, 250, 285, 290, 295, 300, 305, 310, 315, 320, 325, 330, 335, 340, 345, 350, 355]

class Ball:
    def __init__(self):
        self.set()

    # lança bola
    def set(self):
        self.ball = Turtle('circle')
        self.ball.color('white')
        self.ball.penup()
        self.ball.setheading(random.choice(STARTING_HEADING))
    
    # move bola
    def move(self):
        self.ball.forward(0.3)

    def hide(self):
        self.ball.hideturtle()

    # posição bola
    def xcor(self):
        return int(self.ball.xcor())
    
    def ycor(self):
        return int(self.ball.ycor())
    
    # direção bola
    def heading(self):
        return self.ball.heading()
    
    def setheading(self, heading):
        return self.ball.setheading(heading)
    
    def position(self):
        return self.ball.pos()
    