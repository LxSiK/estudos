from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.speed('fastest')
        self.goto(0,260)
        self.x = 0
        self.update_score()

    def update_score(self):
        self.write(f'Score: {self.x}', font= ('Courier', 20, 'normal'), align='center')
    
    def increase_score(self):
        self.x += 1
        self.clear()
        self.update_score()
    
    def game_over(self):
        self.home()
        self.write('GAME OVER', font=('Courier', 20, 'normal'), align='center')