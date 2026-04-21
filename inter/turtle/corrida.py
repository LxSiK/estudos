import turtle
import random

COORDENADAS = [-400, -200, 0, 200, 400]
def cria_tartaruga(cor):
    tartaruga = turtle.Turtle()
    tartaruga.shape('turtle')
    tartaruga.setheading(90)
    tartaruga.penup()
    tartaruga.color(cor)
    coordenada_x = random.choice(COORDENADAS)
    COORDENADAS.remove(coordenada_x)
    tartaruga.goto(coordenada_x, -300)
    return tartaruga

tela = turtle.Screen()
tela.bgcolor('black')

azul = cria_tartaruga('blue')
rosa = cria_tartaruga('pink')
verde = cria_tartaruga('green')
vermelho = cria_tartaruga('red')
amarelo = cria_tartaruga('yellow')

tela.mainloop()