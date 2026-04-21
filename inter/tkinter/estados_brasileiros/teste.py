import pandas as pd

dados = pd.read_csv('estados.csv')
lista_estados = dados.estado.to_list()
#lista_esquecidos = []
lista_aprendidos = []


while len(lista_aprendidos) <= len(lista_estados):
    estado = input('Estado: ')
    
    if estado != 'N':
        if estado in lista_estados:
            lista_aprendidos.append(estado)
    
    else:
        lista_esquecidos = [estado for estado in lista_estados if estado not in lista_aprendidos]
        break

#print(f'Lista Aprendidos: {lista_aprendidos}')
#print(f'Lista Esquecidos: {lista_esquecidos}')

csv_aprendizado = pd.DataFrame(lista_esquecidos)
csv_aprendizado.to_csv('aprendizado.csv', header=False, index=False)


#lista = pd.DataFrame(dados.estado)
#lista.to_csv('lista_estados.csv', header=False, index=False)



#lista_estados = ''
#
#for texto in dados_lista:
#    lista_estados += f'{texto}\n'
#
#with open ('lista_estados.csv', 'w') as arquivo:
#    arquivo.write(lista_estados)