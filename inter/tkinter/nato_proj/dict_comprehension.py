sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
result = {character:len(character) for character in sentence.split()}
#print(result)

weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}
weather_f = {day:temperature * 9/5 + 32 for (day, temperature) in weather_c.items()}
#print(weather_f)


import pandas as pd
import random

list_estudantes = ['Joao', 'Maria', 'Jose', 'Ana']
list_notas = [random.randint(0,10) for estudante in list_estudantes]
dict_estudantes = {
        'estudante': list_estudantes,
        'nota': list_notas,
        }
df_estudantes = pd.DataFrame(dict_estudantes)

for (index, row) in df_estudantes.iterrows():
    if row.nota >= 5:
        print(row.estudante, row.nota)
    

'''
list_notas = []
for nota in range(len(list_estudantes)):
    nota = random.randint(0,10)
    list_notas.append(nota)

while len(list_notas) < len(list_estudantes):
        list_notas.append(random.randint(0,10))
'''