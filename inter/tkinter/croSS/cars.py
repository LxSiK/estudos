from turtle import Turtle
import random

INITIAL_POSITIONS_LEFT = [(-300, -150), (-300, 10), (-300, 100), (-300, 150)]
INITIAL_POSITIONS_RIGHT = [(300, -200), (300, -40), (300, 200), (300, 250)]

class Cars(Turtle):
    def __init__(self):
        super().__init__()
        self.movement = 10
        self.set()

    def set(self):
        self.penup()
        self.shape('square')
        self.color('white')
        self.shapesize(stretch_wid = 1, stretch_len = 3)
        
        heading = random.randrange(0,2)
        if heading == 0:
            self.setheading(360)
            self.setposition(random.choice(INITIAL_POSITIONS_LEFT))
        else:
            self.setheading(180)
            self.setposition(random.choice(INITIAL_POSITIONS_RIGHT))

    def move(self):
        self.forward(self.movement)
    
    def faster(self):
        self.movement += 10

    def restart(self):
        self.movement = 10