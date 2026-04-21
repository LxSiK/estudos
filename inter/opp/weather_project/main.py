'''
import csv

with open('weather_data.csv') as data:
    data = csv.reader(data)
    temperatures = []
    for row in data:
        if row[1] != 'temp':
            temperatures.append(int(row[1]))
    

print(temperatures)
'''

import pandas as pd

dados = pd.read_csv('weather_data.csv')

'''
lista_temperaturas = dados['temp'].to_list()
print(lista_temperaturas)

media = dados['temp'].mean()
print(f'{media:.1f}')

alta_temperatura = dados['temp'].max()
baixa_temperatura = dados['temp'].min()
print(alta_temperatura)
print(baixa_temperatura)

print(dados[dados.temp == alta_temperatura])
'''

monday = dados[dados.day == 'Monday']
celsius = monday.temp[0]
print(f'{(celsius * 9/5) + 32} F')

