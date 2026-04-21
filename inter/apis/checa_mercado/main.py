import requests, json, smtplib
from datetime import datetime
from twilio.rest import Client
import os


def alphavantage_json():
    with open('dados.json') as arquivo:
        API_DATA = json.load(arquivo)
    return API_DATA['Time Series (Daily)']

def news_json():
    with open('news.json') as arquivo:
        API_DATA = json.load(arquivo)
    return API_DATA

def api_alphavantage():
    alpha_key = os.environ['ALPHA_KEY']
    parametros = {'function':'TIME_SERIES_DAILY',
                  'symbol':'NVDA',
                  'apikey':alpha_key}
    r = requests.get(url='https://www.alphavantage.co/query', params=parametros)
    dados = r.json()
    with open('dados.json', 'w') as arquivo:
        arquivo.write(json.dumps(dados, indent=4, sort_keys=True))
        arquivo.close()
    return dados['Time Series (Daily)']
    
def dez_porcento(API_DATA):
    dados = sorted(API_DATA.items())
    fechamentos = [datas for datas in dados[-2:]]

    anteontem = fechamentos[0]
    data_anteontem = f"{anteontem[0].split('-')[2]}/{anteontem[0].split('-')[1]}"
    valor_anteontem = float(anteontem[1]['4. close'])

    ontem = fechamentos[1]
    data_ontem = f"{ontem[0].split('-')[2]}/{ontem[0].split('-')[1]}"
    valor_ontem = float(ontem[1]['4. close'])

    diferenca = abs(valor_ontem - valor_anteontem)
    porcentagem = (diferenca / valor_anteontem) * 100

    print(f'{data_anteontem} ', end='.......... ')
    print(f'(USD) ${valor_anteontem:.2f}')
    print(f'{data_ontem} ', end='.......... ')
    print(f'(USD) ${valor_ontem:.2f}')

    if valor_ontem > valor_anteontem:
        print(f' + {porcentagem:.2f}%'.rjust(30,'.'))
    else:
        print(f' - {porcentagem:.2f}%'.rjust(30,'.'))
    
    if porcentagem >= 2:
        return True
    else:
        return False

def api_news():
    tempo = datetime.now()
    hoje = str(tempo.today())[0:10]
    
    news_key = os.environ['NEWS_KEY']
    parametros = {'q': 'NVIDIA',
                  'from': hoje,
                  'sortBy': 'popularity',
                  'apiKey': news_key}
    r = requests.get(url='https://newsapi.org/v2/everything?', params=parametros)
    dados = r.json()
    with open('news.json', 'w') as arquivo:
        arquivo.write(json.dumps(dados, indent=4, sort_keys=True))
        arquivo.close()
    
    return dados
    
def formata_news(NOTICIAS):
    noticias = NOTICIAS
    mensagem = ''
    for noticia in noticias['articles'][:3]:
        titulo = noticia['title']
        descricao = noticia['description']
        dia = noticia['publishedAt'][:10]
        url = noticia['url']
        
        mensagem = f'Publicação: {dia}\nTítulo: {titulo}\nConteúdo: {descricao}\nURL: {url}\n'
        #envia_whats(mensagem)
        envia_email(mensagem)

def envia_whats(MENSAGEM):
    sid_conta = os.environ['WHATSAPP_SID']
    auth_token = os.environ['WHATSAPP_TOKEN']
    client = Client(sid_conta, auth_token)

    client.messages.create(
                            from_=f'whatsapp:{os.environ['TWILLIO']}', 
                            body=MENSAGEM,
                            to=f'whatsapp:{os.environ['WHATSAPP']}')

def envia_email(MENSAGEM):
    REMETENTE = os.environ['EMAIL']
    SENHA = os.environ['PASSWORD']
    DESTINATARIO = os.environ['EMAIL']
    with smtplib.SMTP('smtp.gmail.com:587') as conexao:
        conexao.starttls()
        conexao.login(user=REMETENTE, password=SENHA)
        conexao.sendmail(
                        from_addr=REMETENTE,
                        to_addrs=DESTINATARIO,
                        msg=f'Subject: API NEWS\n\n{MENSAGEM}')

if dez_porcento(alphavantage_json()):
    formata_news(news_json())
