from turtle import Turtle

class P_nG:
    def __init__(self):
        pass

    def set(self, x, y):
        self.p_nG = Turtle('square')
        self.p_nG.shapesize(stretch_wid=1, stretch_len=5)
        self.p_nG.color('white')
        self.p_nG.penup()
        self.p_nG.setheading(90)
        self.p_nG.setposition(x, y)

    # move
    def up(self):
        self.p_nG.forward(20)

    def down(self):
        self.p_nG.backward(20)

    def follow_up(self):
        self.p_nG.forward(0.15)
    
    def follow_down(self):
        self.p_nG.backward(0.15)

    # posição
    def ycor(self):
        return self.p_nG.ycor()
    
    def distance(self, x):
        return self.p_nG.distance(x)
    