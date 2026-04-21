with open('exemplar.txt') as texto:
    carta = texto.read()

with open('nomes.txt') as nomes:
    nomes = nomes.read()
    lista_nomes = nomes.split('\n')

class Alterador():
    def __init__(self):
        self.original = carta
        self.lista_nomes = lista_nomes
        self.lista_cartas = []
    
    def mostrar_original(self):
        print(self.original)
    
    def cartas(self):
        for nome in lista_nomes:
            nova_carta = carta.replace('[nome]', nome)
            self.lista_cartas.append(nova_carta)
        
            for carta_alterada in self.lista_cartas:
                with open(f'./output/{nome}.txt', 'w') as arquivo:
                    arquivo.write(f'{carta_alterada}')
    
