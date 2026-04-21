from turtle import Turtle, Screen
import random

s = Screen()
s.setup(width=1000, height=800)
player = s.textinput('Choose your color:', 'Blue, Green, Yellow, Red or Black').capitalize()

colors = ['blue', 'green', 'yellow', 'red', 'black']
y_pos = [200, 100, 0, -100, -200]
turtles = []
position = []

def report(position):
    for index in range(0,5):
        if position[index].pencolor().capitalize() == player:
            print('[PLAYER]: ', end='   ')
        else:
            print('[PC]:   ', end='     ')
        
        print(f'{index + 1}° {position[index].pencolor().capitalize()}')
        
        

for index in range(0,5):
    t = Turtle(shape='turtle')
    t.color(colors[index])
    t.penup()
    t.goto(x=-450, y=y_pos[index])
    turtles.append(t)

while True:
    for turtle in turtles:
        turtle.forward(random.randrange(0,10))
        if turtle.xcor() >= 400:
            turtles.remove(turtle) 
            position.append(turtle)
    
    if len(turtles) == 0:
        break

report(position)
