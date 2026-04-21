import json

with open('dados.json') as arquivo:
    API_DATA = json.load(arquivo)

dados = sorted(API_DATA['Time Series (Daily)'].items())

fechamentos = [datas for datas in dados[-2:]]

anteontem = fechamentos[0]
data_anteontem = f"{anteontem[0].split('-')[2]}/{anteontem[0].split('-')[1]}"
valor_anteontem = float(anteontem[1]['4. close'])

ontem = fechamentos[1]
data_ontem = f"{ontem[0].split('-')[2]}/{ontem[0].split('-')[1]}"
valor_ontem = float(ontem[1]['4. close'])

diferenca = abs(valor_ontem - valor_anteontem)
porcentagem = (diferenca / valor_anteontem) * 100

print(f'{data_anteontem} - USD: ${valor_anteontem:.2f}')
print(f'{data_ontem} - USD: ${valor_ontem:.2f}')

if valor_ontem > valor_anteontem:
    print(f' + {porcentagem:.2f}%'.rjust(30,'.'))
else:
    print(f' - {porcentagem:.2f}%'.rjust(30,'.'))

'''
# 10% de um valor é (x * 0.1) 
anteontem = 100
ontem = 92
diferenca = abs(ontem - anteontem)
porcentagem = (diferenca / anteontem) * 100

if diferenca >= (anteontem * 0.1):
    if ontem > anteontem:
        print(f'Aumentou: {porcentagem}%')
    else:
        print(f'Diminuiu: {porcentagem}%')
else:
    print('Menor que 10%')
'''