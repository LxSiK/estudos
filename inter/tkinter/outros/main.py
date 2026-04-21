from tkinter import *
from clicador import Clicador

def clique_1():
    num_cliques = clicador.registra_clique()
    nome = campo_entrada.get()
    resul_cliques = Label(text=f'{nome} clicou {num_cliques}x')
    resul_cliques.place(relx=0.5,rely=0.7, anchor='center')
    rotulo_2.config(text=f'MOTIVO:')

def clique_2():
    print(campo_incremento.get())

def clique_3():
    print(opcao.get())

def clique_4():
    print(opcao_botao.get())

clicador = Clicador()

root = Tk()
root.title('GUI')
root.geometry('2000x1015+0+0')

rotulo_1 = Label(text='NOME:', font=('Arial', 18))
rotulo_1.place(relx=0.4,rely=0.05,anchor='center')

campo_entrada = Entry()
campo_entrada.focus()
campo_entrada.place(relx=0.5, rely=0.05, anchor='center')

botao = Button(text='NÃO CLIQUE', font=('Arial', 18), command=clique_1)
botao.place(relx=0.5,rely=0.1, anchor='center')

rotulo_2 = Label(text='', font=('Arial', 18))
rotulo_2.place(relx=0.4,rely=0.167, anchor='center')
#label['text'] = 'É O TUDO'

texto = Text(height=5, width=20)
texto.place(relx=0.5,rely=0.2, anchor='center')

rotulo_3 = Label(text='ANO:', font=('Arial', 18))
rotulo_3.place(relx=0.41, rely=0.3, anchor='center')

campo_incremento = Spinbox(from_=1800, to=2025, width=4, command=clique_2)
campo_incremento.place(relx=0.471,rely=0.3, anchor='center')

rotulo_4 = Label(text='MÊS:', font=('Arial', 18))
rotulo_4.place(relx=0.41, rely=0.36, anchor='center')

barra_deslizante = Scale(from_=1, to=5, width=20)
barra_deslizante.place(relx=0.46,rely=0.4, anchor='center')

opcao = IntVar()
caixa_selecao = Checkbutton(text='Ocidente?', variable=opcao, command=clique_3)
caixa_selecao.place(relx=0.476, rely=0.5, anchor='center')

opcao_botao = IntVar()
botao_opcao_1 = Radiobutton(text='1.', value=1, variable=opcao_botao, command=clique_4)
botao_opcao_1.place(relx=0.462, rely=0.55, anchor='center')
botao_opcao_2 = Radiobutton(text='2.', value=2, variable=opcao_botao, command=clique_4)
botao_opcao_2.place(relx=0.462, rely=0.565, anchor='center')
root.mainloop()