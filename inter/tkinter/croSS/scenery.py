from turtle import Turtle

# posições do cenário
ROADS_POSITIONS = [(0, 210), (0, 160), (0, 110), (0, -30), (0, -190)]
SIDEWALK_POSITIONS = [(0, 270), (0, 70), (0, 30), (0, -70), (0, -130), (0, -230)]

# cenário
class Scenery(Turtle):
    def __init__(self):
        super().__init__()
        self.set()
        self.road()
    
    # configurações
    def set(self):
        self.hideturtle()
        self.penup()
        self.color('white')

    def road(self):
        # rua
        for position in ROADS_POSITIONS:
            self.setposition(position)
            self.color('white')
            self.write(' - '*20, align='center', font=('Arial', 24, 'bold'))
        
        # calçada
        for position in SIDEWALK_POSITIONS:
            self.setposition(position)
            self.color('white')
            self.write('_'*35, align='center', font=('Arial', 24, 'bold'))

# score
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 0
        with open('highest_score.txt') as file:
            self.highest_score = int(file.read())
        self.set()
        
    # configurações
    def set(self):
        self.clear()
        Scenery.set(self)
        # level atual
        self.setposition(-280, 270)
        self.write(f'Level: {self.level}', align='left', font=('Arial', 18, 'normal'))
        # level mais alto
        self.setposition(110, 270)
        self.write(f'Highest Level: {self.highest_score}', align='left', font=('Arial', 18, 'normal'))
    
    # aumenta score
    def level_up(self):
        self.level += 1
        self.set()
    
    def restart(self):
        # atualiza level mais alto
        if self.level > self.highest_score:
            self.highest_score = self.level
            with open('highest_score.txt', mode='w') as file:
                file.write(str(self.highest_score))
        self.level = 0
        self.set()