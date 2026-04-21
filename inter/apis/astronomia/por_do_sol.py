import requests

latitude = -10.909350
longitude = -37.074402
parametros = {'lat': latitude,
              'lng': longitude,
              'formatted': 0,
}
response = requests.get(url='https://api.sunrise-sunset.org/json', params=parametros)
response.raise_for_status()
dados = response.json()

nascer_do_sol = dados['results']['sunrise']
hora_nascer = int(nascer_do_sol.split('T')[1].split(':')[0]) - 3
minutos_nascer = nascer_do_sol.split('T')[1].split(':')[1]
nascer_do_sol = f'{hora_nascer:02}:{minutos_nascer}'

por_do_sol = dados['results']['sunset']
hora_por = int(por_do_sol.split('T')[1].split(':')[0]) - 3
minutos_por = por_do_sol.split('T')[1].split(':')[1]
por_do_sol = f'{hora_por:02}:{minutos_por}'

print(f'''Horário:
        Nascer: {nascer_do_sol}
        Por:    {por_do_sol}''')