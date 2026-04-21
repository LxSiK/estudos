import random

CALENDARIO = {
        'JANEIRO': 31,
        'FEVEREIRO':29,
        'MARÇO': 31,
        'ABRIL':30,
        'MAIO':31,
        'JUNHO':30,
        'JULHO':31,
        'AGOSTO':31,
        'SETEMBRO':30,
        'OUTUBRO':31,
        'NOVEMBRO':30,
        'DEZEMBRO':31,
        }

SIGNOS = {
        'ÁRIES': (79, 110),
        'TOURO': (110, 140),
        'GÊMEOS': (140, 170),
        #'CÂNCER': (-10, 19),
        #'LEÃO': (-10, 19),
        #'VIRGEM': (-10, 19),
        #'LIBRA': (-10, 19),
        #'ESCORPIÃO': (-10, 19),
        #'SAGITÁRIO': (-10, 19),
        'CAPRICÓRNIO': (-10, 19),
        'AQUÁRIO': (19, 49),
        'PEIXES': (49, 79),
        }

ano = random.randrange(0, 3000)
print(ano)

# checa se ano é não bissexto, caso sim: subtrai um dia de fevereiro 
if not (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
    CALENDARIO['FEVEREIRO'] -= 1
    print('não bissexto')
else:
    print('bissexto')
print(sum(CALENDARIO.values()))

# cria calendário atribuindo dia para cada mês
DIAS = []
for chave, valor in CALENDARIO.items():
    #DIAS.append(chave)
    for dia in range(1, valor +1):
        DIAS.append(dia)
print(DIAS)

#DATAS = {}
#for signo, (inicio, fim) in SIGNOS.items():


