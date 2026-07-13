cadeiras_disponiveis = [] * 2
clientes_cadastrados = []

class Cadastro:
    def __init__(self, nome, idade, telefone,numero_ingresso):
        self.nome = nome 
        self.idade = idade 
        self.telefone = telefone
        self.numero_ingresso = numero_ingresso
        
    def __repr__(self):
        return f"Cadastro(Nome: {self.nome}, Idade: {self.idade}, Telefone: {self.telefone}, Numero do ingresso: {self.numero_ingresso})"
            
            
    
def cadastrar():
    nome = input('Informe seu nome ')
    
    nascimento = int(input('Informe seu ano de nascimento '))
    
    telefone = input('Informe seu número de telefone  ')
    
    idade = 2026 - nascimento
    
    
    global cadeiras_disponiveis
    numeroIngresso = len(cadeiras_disponiveis) + 1
    
    pessoa = Cadastro(nome= nome, idade= idade, telefone= telefone, numero_ingresso = numeroIngresso )
    
    cadeiras_disponiveis.append(numeroIngresso)
    
    clientes_cadastrados.append(pessoa)
    
    
    
cadastrar()
print(cadeiras_disponiveis)
print(clientes_cadastrados)
    