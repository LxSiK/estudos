import pandas as pd
from random import randint

with open('./data/french_words.csv', 'r') as arquivo:
    csv = pd.read_csv(arquivo)
    arquivo.close()

dados = pd.DataFrame(csv)
escolha = randint(0, len(dados))

frances = dados['French'].to_list()
ingles = dados['English'].to_list()

print(len(frances), len(ingles))
print(frances[escolha], ingles[escolha])

frances.remove(frances[escolha])
ingles.remove(ingles[escolha])

words_to_learn = pd.DataFrame({'French':frances, 'English': ingles})
words_to_learn.to_csv('words_to_learn.csv', index=False)
print(len(frances), len(ingles))
