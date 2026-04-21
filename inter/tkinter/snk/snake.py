from turtle import Turtle

INI_POS = [(0,0),(-20,0),(-40,0)]

class Snake:
    def __init__(self):
        self.snake = []
        self.set_snake()
        self.head = self.snake[0]
        self.tail = self.snake[-1]

    def set_snake(self):
        for position in INI_POS:
            self.add_snake(position)
    
    def tail_move(self):
        for index in range(len(self.snake) -1, 0, -1):
            x = self.snake[index -1].xcor()
            y = self.snake[index -1].ycor()
            self.snake[index].goto(x, y)
        self.head.forward(20)
    
    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

    def add_snake(self, position):
            tail = Turtle('square')
            tail.color('green')
            tail.penup()
            tail.goto(position)
            self.snake.append(tail)