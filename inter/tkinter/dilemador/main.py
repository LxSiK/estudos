from tkinter import *

def envia():
    string = ''
    with open('nomes.csv', 'r') as nomes:
        lista_nomes = [nome for nome in nomes]
        lista_nomes.append(f'{nome.get().upper()}')
        lista_nomes.sort()
        with open('nomes.csv', 'w') as dados:
            string = ','.join(lista_nomes)
            dados.write(string)
            dados.close()
    atualiza()
    nome.delete(0, END)
    
def atualiza():
    with open('nomes.csv', 'r') as nomes:
        lista_nomes = [nome for nome in nomes]
        lista_nomes.sort()
        cada = ''.join(lista_nomes)
        nomear = cada.replace(',', '\n')
        print(nomear)
        #for index in range(len(lista_nomes)):
        #    print(index)
        #    nome += f'{index}:{lista_nomes[index]}'
        #nomes.close()
    #nome = nome.replace(',','\n')
    #exibir = Label(text=nome)
    #exibir.grid(column=2, row= 0, rowspan=2)

root = Tk()

texto = Label(text='Nome: ')
texto.grid(column=0, row=0)

nome = Entry()
nome.grid(column=1, row=0)

botao_enviar = Button(text='Enviar', command=envia)
botao_enviar.grid(column=1, row=1)


root.mainloop()