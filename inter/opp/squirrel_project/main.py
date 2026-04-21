import pandas as pd

dados = pd.read_csv('2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv')
gray_count = len(dados[dados['Primary Fur Color'] == 'Gray'])
red_count = len(dados[dados['Primary Fur Color'] == 'Cinnamon'])
black_count = len(dados[dados['Primary Fur Color'] == 'Black'])

df = pd.DataFrame({
                    'Cores':['Cinza', 'Vermelho', 'Preto'],
                    'Contagem':[gray_count, red_count, black_count]
                   })

df.to_csv('resultado.csv', index = False)