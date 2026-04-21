from tkinter import *
import pandas as pd
from random import randint

def traducao():
    canvas.itemconfig(fundo, image=carta_tras)
    canvas.itemconfig(idioma, text='English', fill='white')
    canvas.itemconfig(palavra, text=ingles[escolha], fill='white')

def nova_palavra():
    try:
        with open('./data/words_to_learn.csv', 'r') as arquivo:
            csv = pd.read_csv(arquivo)
    except:
        with open('./data/french_words.csv', 'r') as arquivo:
            csv = pd.read_csv(arquivo)
    finally:
            arquivo.close()
    
    global dados
    global escolha
    global frances
    global ingles
    
    dados = pd.DataFrame(csv)
    escolha = randint(0, len(dados))
    frances = dados['French'].to_list()
    ingles = dados['English'].to_list()
    
    
    canvas.itemconfig(idioma, text='French', fill='black')
    canvas.itemconfig(palavra, text=frances[escolha], fill='black')
    canvas.itemconfig(fundo, image=carta_frente)
    
    root.after(3000, traducao)
    
def excluir_palavra():
    frances.remove(frances[escolha])
    ingles.remove(ingles[escolha])

    words_to_learn = pd.DataFrame({'French': frances, 'English': ingles})
    words_to_learn.to_csv('./data/words_to_learn.csv', index=False)
    
    nova_palavra()

root = Tk()
root.title('FLASHCARD')
#root.geometry('800x800+500+100')
#root.eval('tk::PlaceWindow . center')
root.config(padx=50, pady=50, bg='#B1DDC6')

carta_frente = PhotoImage(file='./images/card_front.png')
carta_tras = PhotoImage(file='./images/card_back.png')
certo = PhotoImage(file='./images/right.png')
errado = PhotoImage(file='./images/wrong.png')

canvas = Canvas(width=800, height=526, background='#B1DDC6', highlightthickness=0)
fundo = canvas.create_image(400, 253, image=carta_frente)
idioma = canvas.create_text(400, 150, text='Idioma', font=('Arial', 40, 'italic'))
palavra = canvas.create_text(400, 253, text='Palavra', font=('Arial', 60, 'bold'))
canvas.grid(row=0, column=0, columnspan=2)

botao_errado = Button(image=errado, command=nova_palavra, borderwidth=0, highlightthickness=0)
botao_errado.grid(row=1, column=0)

botao_certo = Button(image=certo, command=excluir_palavra, borderwidth=0, highlightthickness=0)
botao_certo.grid(row=1, column=1)


root.after(3000, nova_palavra)
root.mainloop()