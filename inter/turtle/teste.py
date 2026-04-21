import turtle

pincel = turtle.Turtle()
tela = turtle.Screen()

for curva in range(19):
    pincel.forward(5)
    pincel.left(10)

pincel.left(80)
pincel.forward(100)

tela.exitonclick()