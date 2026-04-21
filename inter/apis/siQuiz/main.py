from html import unescape
from quiz import SiQuiz
from tkinter import *

quiz = SiQuiz()
score = 0
cliques = 0

def desabilita_botoes():
    botao_verdadeiro.config(state='disabled')
    botao_falso.config(state='disabled')
    root.after(1000,rehabilita_botoes)

def rehabilita_botoes():
    botao_verdadeiro.config(state='active')
    botao_falso.config(state='active')

def checa_cliques():
    global cliques
    if cliques % 10 == 0:
        desabilita_botoes()

def pergunta():
    global resposta
    bloco = quiz.atualiza_pergunta()
    pergunta = bloco['pergunta']
    resposta = bloco['resposta']

    canvas.itemconfig(texto_pergunta, text=f'{unescape(pergunta)} {unescape(resposta)}')

def checa_resposta(valor):
    global resposta, score, cliques
    cliques += 1
    checa_cliques()

    if valor == resposta:
        score += 1
    else:
        score = 0
    texto_score.config(text=f'Score: {score}')

    pergunta()

def checa_verdadeiro():
    checa_resposta(valor = 'True')
    
def checa_falso():
    checa_resposta(valor = 'False')

root = Tk()
root.config(padx=20, pady=20, background='#375362')

canvas = Canvas(width=400, height=300)
texto_pergunta = canvas.create_text(200, 150, text='', font=('Arial', 20, 'italic'), width=350, justify='left', fill='#375362')
canvas.grid(column=0, columnspan=2, row=1, pady=50)

texto_score = Label(text=f'Score: {score}', font=('Arial', 20), background='#375362', fg='white')
texto_score.grid(column=1, row=0)

verdadeiro_png = PhotoImage(file='./images/true.png')
botao_verdadeiro = Button(command=checa_verdadeiro, image=verdadeiro_png, highlightthickness=0)
botao_verdadeiro.grid(column=0, row=2)

falso_png = PhotoImage(file='./images/false.png')
botao_falso = Button(command=checa_falso, image=falso_png, highlightthickness=0)
botao_falso.grid(column=1, row=2)


pergunta()
root.mainloop()
