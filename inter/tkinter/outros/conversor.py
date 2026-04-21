from tkinter import *

def envio():
    valor = int(resposta.get())
    kilometro = valor * 1.60934
    milha.config(text=kilometro)

root = Tk()
root.title('MILHA PARA KM')
root.minsize(width=200,height=100)
root.config(padx=20, pady=20)

texto = Label(text='É igual a')
texto.grid(column=0, row=1)

texto_km = Label(text='Kilômetros')
texto_km.grid(column=2,row=1)

texto_milha = Label(text='Milha')
texto_milha.grid(column=2,row=0)

resposta = Entry()
resposta.config(width=5)
resposta.grid(column=1,row=0)
resposta.focus()

enviar = Button(text='Enviar', font=('Arial', 14), command=envio)
enviar.config(width=5)
enviar.grid(column=1,row=2)

milha = Label(text=0)
milha.grid(column=1, row=1)



root.mainloop()