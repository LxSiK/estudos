from turtle import Screen
from chicken import Chicken
from cars import Cars
from scenery import Scenery, Score
import time

# tela
screen = Screen()
screen.title('CroSS')
screen.setup(600,600)
screen.bgcolor('black')
screen.tracer(0)

# atores
chicken = Chicken()
cars = Cars()
scenery = Scenery()
#score = Score()

# controles
screen.listen()
screen.onkey(chicken.move_forward, 'Up')
screen.onkey(chicken.move_backward, 'Down')
screen.onkey(chicken.move_left, 'Left')
screen.onkey(chicken.move_right, 'Right')
screen.onkey(screen.bye, 'x')

while True:
    screen.update()
    time.sleep(0.01)
    
    # move carro
    cars.move()

    # novo carro
    if cars.xcor() > 330 or cars.xcor() < -330:
        cars.set()

    # atravessa rua
    if chicken.ycor() > 250:
        chicken.set()
        #score.level_up()
        cars.faster()

    # atropela
    if chicken.distance(cars) < 28:
        chicken.death()
        #score.restart()
        cars.restart()
        chicken.set()