from tkinter import *
import requests

root = Tk()
root.title('Sabedoria do Kanye')
root.config(padx=50, pady=50)

def gerar_citacao():
    response = requests.get(url='https://api.kanye.rest/')
    citacao = response.json()
    canvas.itemconfig(frase, text=citacao['quote'], font=('Arial', 20, 'bold'))

canvas = Canvas(width=300, height=414)
img_fundo = PhotoImage(file='./background.png')
fundo = canvas.create_image(150, 207, image=img_fundo)
frase = canvas.create_text(150,207, text='Clique no Kanye para uma dose de sabedoria:', width= 250, font=("Arial", 30, "bold"))
canvas.grid(row= 0, column=0)

img_kanye = PhotoImage(file='./kanye.png')
kanye = Button(command=gerar_citacao, image=img_kanye, borderwidth=0)
kanye.grid(row=1, column=0)

root.mainloop()