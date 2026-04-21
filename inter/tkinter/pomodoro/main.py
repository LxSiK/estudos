from tkinter import *
from tkinter import messagebox

import math

VERDE = '#5CB338'
VERMELHO = '#FB4141'
AMARELO = '#ECE852'
LARANJA = '#FFC145'
BRANCO = '#F4F3F8'
FONTE = '@Gulim'
ATIVIDADE = 3
DESCANSO = 1
DESCANSO_LONGO = 2
ciclos = 0
contador = None

def reiniciar_contador():
    root.after_cancel(contador)
    canvas.itemconfig(relogio, text = '00:00')
    global ciclos
    ciclos = 0

def iniciar_contagem():
    global ciclos
    ciclos += 1
    
    atividade = ATIVIDADE
    descanso = DESCANSO
    descanso_longo = DESCANSO_LONGO

    if ciclos > 8:
        messagebox.showinfo('FIM', 'CICLOS CONCLUÍDOS')
        reiniciar_contador()
        mensagem.config(text = f'FIM')
    elif ciclos % 8 == 0:
        contagem(descanso_longo)
        mensagem_ciclo.config(text = f'Ciclo: {ciclos}')
        mensagem.config(text = 'DESCANSO LONGO')
    elif ciclos % 2 == 0: 
        contagem(descanso)
        mensagem_ciclo.config(text = f'Ciclo: {ciclos}')
        mensagem.config(text = 'DESCANSO BREVE')
    else:
        contagem(atividade)
        mensagem_ciclo.config(text = f'Ciclo: {ciclos}')
        mensagem.config(text = 'EM ATIVIDADE')

def contagem(tempo):
    minutos = math.floor(tempo / 60)
    segundos = tempo % 60
    canvas.itemconfig(relogio, text = f'{minutos:02}:{segundos:02}')

    if tempo >= 0:
        global contador
        contador = root.after(1000, contagem, tempo - 1)
    else:
        iniciar_contagem()

root = Tk()
root.title('LIMONERO')
root.config(padx = 10, pady = 20, background = BRANCO)
#root.grid_rowconfigure(0, weight = 0)

lemon = PhotoImage(file = 'Lemon.png')

canvas = Canvas(width = 634, height = 610, highlightthickness = 0)
canvas.create_image(317, 305, image = lemon)
relogio = canvas.create_text(270, 260, text = '00:00', font = (FONTE, 98, 'bold'), fill = VERMELHO)
canvas.grid(column = 0, row = 0)


iniciar = Button(command = iniciar_contagem, text = 'INÍCIO', font = (FONTE, 15, 'bold'), fg = VERMELHO, bg = BRANCO, highlightthickness = 0, width = 6)
iniciar.place(relx = 0.05, rely = 0.875)

reiniciar = Button(command = reiniciar_contador, text = 'REINÍCIO', font = (FONTE, 15, 'bold'), fg = VERMELHO, bg = BRANCO, highlightthickness = 0, width = 6)
reiniciar.place(relx = 0.05, rely = 0.925)

mensagem = Label(text = 'limo.nero', font = (FONTE, 18), justify = 'left', bg = BRANCO, fg = VERDE)
mensagem.place(relx = 0.7, rely = 0.015)

mensagem_ciclo = Label(text = 'by LaSik', font = (FONTE, 15), justify = 'left', bg = BRANCO, fg = VERDE)
mensagem_ciclo.place(relx = 0.7, rely = 0.065)

root.mainloop()