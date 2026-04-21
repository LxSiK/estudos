import random

nome = input('Nome: ')
escolhas = ['paga a Coca', 'não paga a Coca']
escolha = random.choice(escolhas)

print(nome, escolha)