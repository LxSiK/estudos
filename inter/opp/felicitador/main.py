from random import choice
import pandas as pd
import datetime as dt
import smtplib, os

def busca_aniversariantes():
    csv = pd.read_csv('modelos/aniversariantes.csv')
    dados_aniversariantes = pd.DataFrame(csv)
    marcador = dt.datetime.now()
    dia = marcador.day
    mes = marcador.month
    aniversariantes = dados_aniversariantes.loc[(dados_aniversariantes['dia'] == dia) & (dados_aniversariantes['mes'] == mes)]
    return aniversariantes

def busca_emails():
    aniversariantes = busca_aniversariantes()
    emails = aniversariantes['email'].to_list()
    return emails

def cria_carta():
    cartas = (open('modelos/carta_1.txt', 'r'), open('modelos/carta_2.txt', 'r'), open('modelos/carta_3.txt', 'r'))
    carta = choice(cartas).read()
    return carta

def cria_mensagens():
    aniversariantes = busca_aniversariantes()
    quantia = aniversariantes['nome'].count()
    mensagens = []
    for contagem in range(quantia):
        nome = aniversariantes.iloc[contagem, 0]
        carta = cria_carta()
        carta = carta.replace('[NOME]', nome)
        mensagens.append(carta)
    return mensagens

def envia_mensagens(mensagem, email):
    with smtplib.SMTP('smtp.gmail.com:587') as conexao:
        conexao.starttls()
        print('< conexão estabelecida >')

        conexao.login(user=os.environ['EMAIL'], 
                      password=os.environ['EMAIL_TOKEN'])
        print('< login estabelecido >')

        conexao.sendmail(from_addr=os.environ['EMAIL'],
                         to_addrs=email,
                         msg=f'Subject:Feliz Aniversario!\n\n{mensagem}')
        print('< email enviado >')

def Felicitador():
    if cria_mensagens():
        print('Hoje é uma data querida!')
        mensagens = cria_mensagens()
        emails = busca_emails()
        quantia = len(mensagens)
        for index in range(quantia):
            mensagem = mensagens[index]
            email = emails[index]
            envia_mensagens(mensagem, email)

    else:
        print('Não há aniversariantes.')

Felicitador()