import turtle

def cima():
    tortuga.setheading(90)
    tortuga.goto(tortuga.xcor(), tortuga.ycor() + 10)

def baixo():
    tortuga.setheading(270)
    tortuga.goto(tortuga.xcor(), tortuga.ycor() - 10)

def esquerda():
    tortuga.setheading(180)
    tortuga.goto(tortuga.xcor() - 10, tortuga.ycor())

def direita():
    tortuga.setheading(0)
    tortuga.goto(tortuga.xcor() + 10, tortuga.ycor())

def marcar():
    tortuga.pendown()

def desmarcar():
    tortuga.penup()

def apagar_tudo():
    tortuga.clear()

screen = turtle.Screen()
screen.title('DESENHO LIVRE')
screen.onkey(cima, 'Up')
screen.onkey(baixo, 'Down')
screen.onkey(esquerda, 'Left')
screen.onkey(direita, 'Right')
screen.onkey(marcar, 'j')
screen.onkey(desmarcar, 'g')
screen.onkey(apagar_tudo, 'f')

screen.listen()

tortuga = turtle
tortuga.shape('turtle')
tortuga.pensize(10)
tortuga.penup()


screen.exitonclick()
