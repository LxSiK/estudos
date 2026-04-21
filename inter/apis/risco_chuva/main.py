import requests, json, smtplib, os
from datetime import datetime
from twilio.rest import Client

LA_PAZ = {'lat': -16.4897, 'lon': -68.1193}
PRADO = {'lat': -17.3326, 'lon': -39.2308}
ARACAJU = {'lat': -10.9095, 'lon': -37.0748}

parametros = {'lat': ARACAJU['lat'],
              'lon': ARACAJU['lon'],
              'units': 'metric',
              'cnt': 4,
              'appid': os.environ['OPENWEATHER_ID']}

openweathermap = requests.get(url='https://api.openweathermap.org/data/2.5/forecast', params=parametros)
openweathermap.raise_for_status()

data = openweathermap.json()
#data_json = json.dumps(data, indent=4)
#with open('data.json', 'w') as arquivo:
#    arquivo.write(data_json)

previsao = False
horario_chuva = []
for list_index in range(len(data['list'])):
    for weather_index in range(len(data['list'][list_index]['weather'])):
        if data['list'][list_index]['weather'][weather_index]['id'] < 700:
            previsao = True
            dt = data['list'][list_index]['dt']
            horario_chuva.append(datetime.fromtimestamp(dt))

def envia_email():
    REMETENTE = os.environ['EMAIL']
    SENHA = os.environ['EMAIL_TOKEN']
    DESTINATARIO = os.environ['EMAIL']
    with smtplib.SMTP('smtp.gmail.com:587') as conexao:
        print('Conectando...')
        conexao.starttls()
        print('Conexão estabelecida...')
        conexao.login(user=REMETENTE, password=SENHA)
        print('Login realizado...')
        conexao.sendmail(from_addr=REMETENTE,
                         to_addrs=DESTINATARIO,
                         msg=f'Subject:PREVISAO CHUVA\n\n{horario_chuva}')
        print('Email enviado.')

def envia_sms():
    sid_conta = os.environ['TWILIO_SID']
    auth_token = os.environ['TWILIO_TOKEN']
    client = Client(sid_conta,auth_token)

    mensagem = client.messages.create(from_='whatsapp:+14155238886',
                                      body=f'{horario_chuva}',
                                      to=f'whatsapp:{os.environ['TWILIO_NUMBER']}')
    print(mensagem.status)

if previsao:
    print(f'Previsão de chuva:')
    for horario in horario_chuva:
        print(f'{horario}')
    envia_sms()
else:    
    print('Sem chuvas pelas próximas 12 horas.')

