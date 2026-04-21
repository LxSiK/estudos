from turtle import Screen
from dados import Dados

dados = Dados()

screen = Screen()
screen.title('ESTADOS BRASILEIROS')
screen.bgpic('mapa_brasil.gif')
screen.bgcolor('#F2F2F2')



desliga = False
while desliga == False:
    dados.escreve_siglas_pontos()
    
    while len(dados.lista) > 0:
        estado = screen.textinput('','Adicione um estado:')
        dados.checa_(estado)

    if screen.textinput('PARABÉNS!', 'VOCÊ COMPLETOU O JOGO!\nJogar novamente?\nOk > Sim | Cancelar > Não') == None:
        desliga = True
    else:
        dados.reinicia_jogo()