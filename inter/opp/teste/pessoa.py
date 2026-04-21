class Pessoa:
    
    def criarPessoa(self):
        nome = input('Nome: ')
        cpf = input('CPF: ')
        pessoa = {'Nome': nome, 'CPF': cpf}
        return pessoa


    def exibePessoa(self, pessoa):
        return print(f"Nome: {pessoa['Nome']}\nCPF: {pessoa['CPF']}")
