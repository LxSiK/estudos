import pandas as pd
import turtle
import time

class Dados():
    def __init__(self):
        super().__init__()
        self.dados = pd.read_csv('estados.csv')
        self.lista = self.carrega_lista()
        self.pontos = self.atores()
        self.siglas = self.atores()
        self.estados = self.atores()
        self.erro = self.atores()

    def atores(self):
        ator = turtle.Turtle()
        ator.hideturtle()
        ator.penup()
        return ator

    def checa_(self, estado):
        if estado in self.lista:
            self.escreve_estados(estado)
            self.lista.remove(estado)
        else:
            self.erro.screen.textinput('RESPOSTA INVÁLIDA', f'"{estado}" não é uma resposta válida.\nDica: observe o uso de letras maiúsculas.\nClique "Enter" para continuar!')
    
    def escreve_siglas_pontos(self):
        y = 300
        for index in range(len(self.dados)):
            self.siglas.goto(-420, y)
            self.siglas.write(self.dados.iloc[index,1], align='left', font=('Arial', 12, 'bold'))
            

            self.pontos.goto(self.dados.iloc[index,2], self.dados.iloc[index,3])
            self.pontos.dot(5,'black')
            
            y -= 25
            
        self.pontos.clear()

    def escreve_estados(self, estado):
        position = self.dados[self.dados['estado'] == estado].index[0]
        y = 300 - (25 * position)
        self.estados.goto(300, y)
        self.estados.write(self.dados.iloc[position,0], align='left', font=('Arial', 12, 'bold'))
        
        self.pontos.goto(self.dados.iloc[position,2], self.dados.iloc[position,3])
        self.pontos.dot(5, 'black')

    def carrega_lista(self):
        return self.dados['estado'].to_list()
    
    def reinicia_jogo(self):
        self.lista = self.carrega_lista()
        self.estados.clear()
        self.siglas.clear()
        self.pontos.clear()