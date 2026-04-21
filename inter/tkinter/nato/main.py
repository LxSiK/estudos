import pandas

data = pandas.read_csv('nato_alfabeto.csv')

dicio_fonetico = {row.letter:row.code for (index, row) in data.iterrows()}
print(dicio_fonetico)

palavra = input('Insira uma palavra: ').upper()

def checa_palavra():
    try:
        lista_saida = [dicio_fonetico[letter] for letter in palavra]
    except KeyError:
        print('Apenas letras serão permitidas.')
        checa_palavra()
    else:
        print(lista_saida)

checa_palavra()