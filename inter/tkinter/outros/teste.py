from tkinter import *


def envio():
    root.title(nome.get())

def apaga():
    root.title('')

root = Tk()
root.title('GUI')
root.minsize(width=500, height=300)

texto = Label(text='Nome:', font=('Arial', 18))
texto.grid(column=0, row=0)

nome = Entry(text='Nome:', font=('Arial', 18))
nome.grid(column=0,row=1)

enviar = Button(text='Enviar', font=('Arial', 18), command=envio)
enviar.grid(column=1, row=2)

nao_enviar = Button(text='Apagar', font=('Arial', 18), command=apaga)
nao_enviar.grid(column=1, row=3)

root.mainloop()