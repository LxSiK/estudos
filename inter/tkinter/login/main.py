from tkinter import *
from tkinter import messagebox, simpledialog
from random import choice, randint, shuffle
import pyperclip
import json

ALFABETO = 'aAbBcCdDeEfFgGhHiIjJkKlLmMnNoOpPqQrRsStTuUvVwWxXyYzZ'
NUMERO = '1234567890'
CARACTER = '*/\?#@+-$%&[]|()'
EMAILS = ['GMAIL', 'HOTMAIL', 'YAHOO']

def gera_senha():
    letras = [choice(ALFABETO) for _ in range(randint(4,6))]
    numeros = [choice(NUMERO) for _ in range(randint(1,3))]
    caracters = [choice(CARACTER) for _ in range(randint(1,3))]

    rascunho = letras + numeros + caracters
    shuffle(rascunho)
    senha = ''.join(rascunho)

    apaga_campo([entry_senha])
    entry_senha.insert(0, senha)
    entry_senha.config(show='')

    pyperclip.copy(senha)

def apaga_campo(campo):
    for entry in campo:
        entry.delete(0, END)

def salva_dados():
    website = entry_website.get()
    usuario = entry_usuario.get()
    senha = entry_senha.get()
    if checkbutton_email_var.get():
        usuario += '@' + spinbox_email.get().lower() + '.com'
    
    if website == '' or usuario == '' or senha == '':
        messagebox.showwarning('Atenção', 'Complete todos os campos')
    else:
        info_json = {website: {'Usuario': usuario, 'Senha': senha}}
        confirma = simpledialog.askstring('Atenção', f'Website: {website}\nUsuário: {usuario}\nSenha: {senha}\n\nInsira senha:', show='*')
        if confirma == senha:
            try:
                with open('data.json', 'r') as dados:
                        infos = json.load(dados)
            except FileNotFoundError:    
                with open('data.json', 'w') as dados:
                    json.dump(info_json, dados, indent=4)
            else:
                with open('data.json', 'w') as dados:
                    infos.update(info_json)
                    json.dump(infos, dados, indent=4)
            finally:        
                apaga_campo([entry_website, entry_usuario, entry_senha])
        else:
            messagebox.showwarning('Atenção', 'Senha incorreta\nTente novamente')

def busca_website():
    website = entry_website.get()
    try:
        with open('data.json', 'r') as dados:
            info = json.load(dados)
    
    except FileNotFoundError:
        messagebox.showwarning('Atenção', f'Nenhum dado existente')
    
    else:
        if website in info:
            usuario = info[website]['Usuario']
            senha = info[website]['Senha']
            messagebox.showinfo(f'{website}', f"Usuário: {usuario}\nSenha: {senha}")
        else:
            messagebox.showwarning('Atenção', f'{website} não encontrado')

def adiciona_email():
    if checkbutton_email_var.get():
        checkbutton_email.grid(column=1, sticky='e')
        
        spinbox_email.grid(row=2, column=2)
    else:
        checkbutton_email.grid(column=2, sticky='')
        spinbox_email.grid_forget()
    

root = Tk()
root.title('PaSSwordS')
root.geometry('450x400')
root.config(padx=50, pady=50)

logo = PhotoImage(file='logo.png')

canvas = Canvas(width=200, height=200)
canvas.create_image(100, 100, image=logo)
canvas.grid(row=0, column=1)

label_website = Label(text='Website:')
label_website.grid(row=1, column=0)

label_usuario = Label(text='Usuário:')
label_usuario.grid(row=2, column=0)

label_senha = Label(text='Senha:')
label_senha.grid(row=3, column=0)

entry_website = Entry(width=24)
entry_website.grid(row=1, column=1, sticky='w')
entry_website.focus()

entry_usuario = Entry(width=24)
entry_usuario.grid(row=2, column=1, sticky='w')

entry_senha = Entry(width=24, show='*')
entry_senha.grid(row=3, column=1, sticky='w')

button_busca = Button(command=busca_website, text='Buscar', font=('Georgia', 8), width=10)
button_busca.grid(row=1, column=2)

checkbutton_email_var = BooleanVar()
checkbutton_email = Checkbutton(command=adiciona_email, text='@', variable=checkbutton_email_var)
checkbutton_email.grid(row=2, column=2)

button_gera_senha = Button(command=gera_senha, text='Gerar', font=('Georgia', 8), width=10)
button_gera_senha.grid(row=3, column=2)

button_ok = Button(command=salva_dados, text='Ok', width=34)
button_ok.grid(row=4, column=1, columnspan=2)

spinbox_email = Spinbox(values=EMAILS, font=('Georgia', 9), justify='center', width=10)

root.mainloop()
