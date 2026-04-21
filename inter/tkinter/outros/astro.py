from tkinter import *
import random

root = Tk()
root.title('astroLogic')
#root.geometry('420x300')

def retorna_valores():
    return print(dia.get(), mes.get(), ano.get())

bloco1 = Label(root, text='---------------')
bloco1.grid(column=0, row=0)

bloco2 = Label(root, text='---------------')
bloco2.grid(column=1, row=0)

bloco3 = Label(root, text='---------------')
bloco3.grid(column=3, row=0)

bloco4 = Label(root, text='---------------')
bloco4.grid(column=4, row=0)

ano = Scale(root, from_=0, to=3000, orient='horizontal', sliderlength=10)
ano.set(random.randrange(0, 3000))
ano.grid(column=2, row=1)

mes = Scale(root, from_=1, to=12, orient='horizontal', sliderlength=10)
mes.set(random.randrange(1, 12))
mes.grid(column=2, row=2)

dia = Scale(root, from_=1, to=31, orient='horizontal', sliderlength=10)
dia.set(random.randrange(1, 31))
dia.grid(column=2,row=3)

atualiza = Button(text='att', font=('Courier', 18), command=retorna_valores)
atualiza.grid(column=2, row=4)
atualiza.config(width=5)

canvas = Canvas(width=2000, height=2000)
ampulheta_img = PhotoImage(file='rb_87054.png')
canvas.create_image(1000, 1000, image=ampulheta_img)
canvas.grid(row=0, column=2)

root.mainloop()