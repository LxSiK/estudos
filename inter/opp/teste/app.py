from pessoa import Pessoa

def exibir():
    index = int(input('Registro: '))
    return index

banco_Pessoa = []
app = Pessoa()

while True:
    x = input('1 - Criar\n2 - Exibir\n: ')
    if x == '1':
        banco_Pessoa += [app.criarPessoa()]
    elif x == '2':
        index = exibir()
        app.exibePessoa(banco_Pessoa[index])