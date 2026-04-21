import pandas as pd

dados_nato = pd.read_csv('nato_phonetic_alphabet.csv')
dict_nato = {row.letra:row.codigo for (index, row) in dados_nato.iterrows()}

palavra = input('Palavra: ').upper()
dict_palavra = {letra:dict_nato[letra] for letra in palavra}
list_palavra = [dict_palavra[letra] for letra in palavra]

print(list_palavra)

