import smtplib, os

remetente = os.environ['EMAIL']
senha = os.environ['EMAIL_TOKEN']
destinatario = os.environ['EMAIL']

with smtplib.SMTP('smtp.gmail.com', 587) as conexao:
    print('iniciando conexão')

    conexao.starttls()
    print('conexão iniciada')

    conexao.login(user=remetente, password=senha)
    print('login realizado')

    conexao.sendmail(from_addr=remetente, to_addrs=destinatario, 
                     msg='Subject:Ola\n\nEste e o corpo da mensagem.'
                     )
    print('email enviado')

print('conexão fechada')