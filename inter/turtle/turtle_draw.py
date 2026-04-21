from turtle import Turtle

tim = Turtle()
tim.speed('slow')

for step in range(200):
    if step % 2 == 0: 
        tim.color('white')
    else:
        tim.color('black')
    tim.forward(2)
