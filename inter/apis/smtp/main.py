import datetime as dt
from random import choice
import smtplib, os

REMETENTE = os.environ['EMAIL']
SENHA = os.environ['EMAIL_TOKEN']
DESTINATARIO = os.environ['EMAIL'], os.environ['EMAIL'], os.environ['EMAIL']

# envia email
def envia_email():
    with smtplib.SMTP('smtp.gmail.com:587') as conexao:
        print('Conectando.')
        
        conexao.starttls()
        print('Conexão estabelecida.')
        
        conexao.login(user=REMETENTE, password=SENHA)
        print('Login realizado.')
        
        conexao.sendmail(from_addr=REMETENTE,
                         to_addrs=DESTINATARIO,
                         msg=f'Subject:Mensagem do dia\n\n{citacao}')
        print('Email enviado.\nConexão finalizada.')

# reconhece dia
def checa_dia():
    now = dt.datetime.now()
    day = now.weekday()
    return day

# carrega e checa txt
def carrega_txt():
    global citacoes
    try:
        with open('remain_quotes.txt', 'r') as txt:
            citacoes = txt.readlines()
    except FileNotFoundError:
        with open('quotes.txt', 'r') as txt:
            citacoes = txt.readlines()
    
    if len(citacoes) > 0:
        return True
    else:
        return False

# escolhe citacao de txt
def escolhe_citacao():
    global citacao
    citacao = choice(citacoes)

# remove citacao
def remove_citacao():
    citacoes.remove(citacao)

# salva citações restantes em txt
def salva_citacoes():
    citacoes_atualizadas = ''.join(citacoes)
    with open('remain_quotes.txt', 'w') as txt:
        txt.write(citacoes_atualizadas)

def programa():
    if carrega_txt():
        escolhe_citacao()
        remove_citacao()
        salva_citacoes()
    else:
        print('Não há mais citações restantes.')

    if checa_dia() == 4:
        envia_email()

programa()