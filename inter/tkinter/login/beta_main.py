from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip

ALFABET0 = 'aAbBcCdDeEfFgGhHiIjJkKlLmMnNoOpPqQrRsStTuUvVwWxXyYzZ'
NUMERO = '1234567890'
CARACTER = '*/\?#@+-$%&[]|()'

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate():
    escolha = {'Alfabeto': ALFABET0, 'Numero': NUMERO, 'Caracter': CARACTER}

    letras = [choice(escolha['Alfabeto']) for _ in range(randint(4,6))]
    numeros = [choice(escolha['Numero']) for _ in range(randint(1,3))]
    caracters = [choice(escolha['Caracter']) for _ in range(randint(1,3))]
    
    senha = letras + numeros + caracters
    shuffle(senha)
    senha = ''.join(senha)
    
    input_password.insert(0, senha)
    input_password.config(show='')

    pyperclip.copy(senha)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    info = {'Website': input_website.get(), 'Username': input_username.get(), 'Password': input_password.get()}
    if info['Website'] == '' or info['Password'] == '':
        messagebox.showwarning('Erro', 'Não deixe campos vazios.')
    else:
        confirma = messagebox.askokcancel('Confirma?', f"Website: {info['Website']}\nEmail/Username: {info['Username']}\nPassword: {info['Password']}")
        if confirma:
            with open('data.csv', 'a') as dados:
                dados.write(f"{info['Website']}, {info['Username']}, {info['Password']}\n")
                dados.close()
            erase() 

def erase():
    input_website.delete(0, END)
    input_username.delete(0, END)
    input_password.delete(0, END)
    input_username.insert(0, '@email.com')
 
# ---------------------------- UI SETUP ------------------------------- #
root = Tk()
root.title('Gerenciador de Senhas')
root.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
logo = PhotoImage(file='logo.png')
canvas.create_image(100,100, image = logo)
canvas.grid(column=1,row=0)

website = Label(text='Website:')
website.grid(column=0, row=1)

input_website = Entry(width=35)
input_website.grid(column=1, columnspan=2, row=1)
input_website.focus()

username = Label(text='Email/Username:')
username.grid(column=0, row=2)

input_username = Entry(width=35)
input_username.insert(0, '@email.com')
input_username.grid(column=1, columnspan=2, row=2)

password = Label(text='Password:')
password.grid(column=0, row=3)

input_password = Entry(width=21, show='*')
input_password.grid(column=1, row=3)

botao_gerarsenha = Button(text='Generate Password', font=('Arial', 8), width=14, command=generate)
botao_gerarsenha.grid(column=2, row=3)

botao_add = Button(text='Add', width=36, command=save)
botao_add.grid(column=1, columnspan=2, row=4)
root.mainloop()