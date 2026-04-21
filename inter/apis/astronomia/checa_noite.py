import requests, datetime

LOCAIS = {'Prado': {'lat': -17.343189, 
                    'lng': -39.218441,
                    'formatted': 0,
                    'tzid': 'America/Bahia'},
          }


parametros = LOCAIS['Prado']
requisicao = requests.get(url='https://api.sunrise-sunset.org/json', params=parametros)
requisicao.raise_for_status()
dados = requisicao.json()

nascer_sol = dados['results']['sunrise']
hora_nascer = int(nascer_sol.split('T')[1].split(':')[0])
minuto_nascer = int(nascer_sol.split('T')[1].split(':')[1])
minutagem_nascer = (hora_nascer * 60) + minuto_nascer
nascer_sol = f'{hora_nascer:02}:{minuto_nascer}'

por_sol = dados['results']['sunset']
hora_por = int(por_sol.split('T')[1].split(':')[0])
minuto_por = int(por_sol.split('T')[1].split(':')[1])
minutagem_por = (hora_por * 60) + minuto_por
por_sol = f'{hora_por:02}:{minuto_por}'

agora = str(datetime.datetime.now())
hora = int(agora.split(' ')[1].split(':')[0])
minuto = int(agora.split(' ')[1].split(':')[1])
minutagem = (hora * 60) + minuto
agora = f'{hora:02}:{minuto:02}'

print(f'Hora:     {agora}\nNascer:   {nascer_sol}\nPôr:      {por_sol}')
if minutagem > minutagem_por or minutagem < minutagem_nascer:
    print('O sol ainda não nasceu.')
else:
    print('O sol ainda não se pôs.')
