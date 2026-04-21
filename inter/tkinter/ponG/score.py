from turtle import Turtle

class Score:
    def __init__(self):
        self.text = Turtle()
        self.score = Turtle()
        self.net = Turtle()
        self.pong = 0
        self.ping = 0
        self.setting()

    # montar placar
    def setting(self):
        for writing in [self.net, self.score, self.text]:
            writing.color('white')
            writing.penup()
            writing.hideturtle()
            writing.speed(10)
        
        self.set_text()
        self.set_score()
        self.set_net()

    # montar texto
    def set_text(self):
        self.text.setposition(0,250)
        self.text.write('SCORE', align='center', font=('Courier', 25, 'bold'))

    # montar pontuação
    def set_score(self):
        self.score.setposition(0, 220)
        self.score.write(f'{self.pong} : {self.ping}', align='center', font=('Courier', 25, 'bold'))
    
    # montar rede
    def set_net(self):
        self.net.setposition(0, 210)
        self.net.setheading(270)
        
        for drawing in range(25):
            self.net.pendown()
            self.net.forward(10)
            self.net.penup()
            self.net.forward(10)

    # atualizar placar
    def update(self):
        self.score.clear()
        self.set_score()