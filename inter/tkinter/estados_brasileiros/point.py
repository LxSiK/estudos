from turtle import Turtle
import pandas as pd
import time

class Ponto(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape('circle')
        self.turtlesize(0.2,0.2,0.2)
        self.dados = pd.read_csv('estados.csv')
        self.siglas = Turtle()
        self.siglas.hideturtle()
        self.siglas.penup()
        self.texto = ''
    
    def cima(self):
        self.goto(self.xcor(), self.ycor() + 5)
    
    def baixo(self):
        self.goto(self.xcor(), self.ycor() - 5)
    
    def esquerda(self):
        self.goto(self.xcor() -5, self.ycor())
    
    def direita(self):
        self.goto(self.xcor() + 5, self.ycor())

    def retorna_posicao(self):
        print(f'X: {self.xcor()}, Y: {self.ycor()}')

    def marca_posicao(self):
        self.dot(5,'red')

    def carrega_pontos(self):
        for index in range(len(self.dados)):
            time.sleep(0.5)
            self.escreve_sigla(index)

            self.hideturtle()
            self.goto(self.dados.iloc[index, 2], self.dados.iloc[index, 3])
            self.dot(5,'black')


    def escreve_sigla(self,index):
        self.siglas.clear()
        self.siglas.goto(-420,-370)
        self.texto += f'{self.dados.iloc[index,1]}\n'
        self.siglas.write(self.texto, align='left', font=('Arial',16,'bold'))

        