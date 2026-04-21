import random 

lista = [numero * 2 for numero in range(1,5)]
print(lista)


nomes = ['Ana', 'Joao', 'Maria', 'Pedro', 'Tiago', 'Jose', 'Julia']
lista_nomes = [nome.upper() for nome in nomes if len(nome) > 4]
print(lista_nomes)

notas = {aluno:random.randint(0,10) for aluno in nomes}
print(notas)

alunos_aprovados = {aluno:nota for (aluno, nota) in notas.items() if nota >=5}
print(alunos_aprovados)



list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
numbers = [int(number) for number in list_of_strings]
result = [number for number in numbers if number % 2 == 0]
print(result)


list_1 = [3,6,5,8,33,12,7,4,72,2,42,13]
list_2 = [3,6,13,5,7,89,12,3,33,34,1,344,42]
in_common = [common for common in list_1 if common in list_2]
print(in_common)
