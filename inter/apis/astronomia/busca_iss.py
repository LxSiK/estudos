import requests
import os
import smtplib
import time
from datetime import datetime


LOCAIS = {'Prado': {'lat': -17.343189, 
                    'lng': -39.218441,
                    'formatted': 0,
                    'tzid': 'America/Bahia'},
          }

def proximidade():
    iss_now = requests.get(url='http://api.open-notify.org/iss-now.json')
    iss_now.raise_for_status()

    posicao_iss = iss_now.json()
    latitude_iss = float(posicao_iss['iss_position']['latitude'])
    longitude_iss = float(posicao_iss['iss_position']['longitude'])

    latitude_eu = LOCAIS['Prado']['lat']
    longitude_eu = LOCAIS['Prado']['lng']
    print(f'> Posição SUA:\n  lat: {latitude_eu:.2f} | lng: {longitude_eu:.2f}')
    print(f'> Posição ISS:\n  lat: {latitude_iss:.2f} | lng: {longitude_iss:.2f}')

    if latitude_eu in range(round(latitude_iss) - 5, round(latitude_iss) +5) and longitude_eu in range(round(longitude_iss) -5, round(longitude_iss) +5):
        return True
    else:
        return False

def noite():
    parametros = LOCAIS['Prado']
    sunrise_sunset = requests.get(url='https://api.sunrise-sunset.org/json', params=parametros)
    sunrise_sunset.raise_for_status()
    dados = sunrise_sunset.json()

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

    agora = str(datetime.now())
    hora = int(agora.split(' ')[1].split(':')[0])
    minuto = int(agora.split(' ')[1].split(':')[1])
    minutagem = (hora * 60) + minuto
    agora = f'{hora:02}:{minuto:02}'

    print(f'> hora: {agora} | nascer: {nascer_sol} | pôr: {por_sol}')
    if minutagem > minutagem_por or minutagem < minutagem_nascer:
        print('  noite')
        return False
    else:
        print('  dia')
        return True
    
def envia_mensagem():
    print('> emitindo aviso')
    with smtplib.SMTP('smtp.gmail.com:587') as conexao:
        conexao.starttls()
        print('> conexão OK')

        conexao.login(user=os.environ['EMAIL'],
                      password=os.environ['EMAIL_TOKEN'])
        print('> login OK')

        conexao.sendmail(from_addr=os.environ['EMAIL'],
                         to_addrs=os.environ['EMAIL'],
                         msg=f'Subject:Olha o ceu!\n\nA Estacao Espacial Internacional esta passando sobre o seu Espaco!')
        print('> email OK')

while True:
    print('> buscando objeto')
    distancia = proximidade()
    horario = noite()

    if distancia and horario:
        envia_mensagem()
    else:
        print('> objeto distante')
    
    time.sleep(60)