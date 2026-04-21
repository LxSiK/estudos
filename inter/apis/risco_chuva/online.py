import requests, os
from datetime import datetime
from twilio.rest import Client

PRADO = {'lat': -17.3326, 'lon': -39.2308}
ARACAJU = {'lat': -10.9095, 'lon': -37.0748}
parametros = {'lat': ARACAJU['lat'],
              'lon': ARACAJU['lon'],
              'units': 'metric',
              'cnt': 4,
              'appid': os.environ['OPENWEATHER_ID']}

openweathermap = requests.get(url='https://api.openweathermap.org/data/2.5/forecast', params=parametros)
openweathermap.raise_for_status()
dados = openweathermap.json()
horario_chuva = ''

def confirma_chuva():
    previsao = False
    lista = dados['list']
    lista_index = len(lista)
    global horario_chuva
    
    for index_lista in range(lista_index):
        clima = dados['list'][index_lista]['weather']
        clima_index = len(clima)
        for index_clima in range(clima_index):
            if clima[index_clima]['id'] < 700:
                previsao = True
                dt = dados['list'][index_lista]['dt']
                datetime_dt = str(datetime.fromtimestamp(dt))
                hora = datetime_dt.split(' ')[1].split(':')[0]
                horario_chuva += f'Previsão de chuva às {hora}.\n'
    return previsao

def envia_sms(msg):
    sid_conta = os.environ['TWILIO_SID']
    auth_token = os.environ['TWILIO_TOKEN']
    client = Client(sid_conta,auth_token)

    mensagem = client.messages.create(from_='whatsapp:+14155238886',
                                      body=msg,
                                      to=f'whatsapp:{os.environ['TWILIO_NUMBER']}')
    print('Mensagem enviada.')

if confirma_chuva():
    envia_sms(msg=horario_chuva)
else:
    envia_sms(msg='Sem previsão de chuva.')