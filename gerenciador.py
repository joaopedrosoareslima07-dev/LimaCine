cadeiras_disponiveis = [1, 2,3,4,5,6,7,8,9,10]  
lugares_ocupados = []
clientes_cadastrados = []

class Cadastro:
    def __init__(self, nome, idade, telefone,numero_ingresso):
        self.nome = nome 
        self.idade = idade 
        self.telefone = telefone
        self.numero_ingresso = numero_ingresso
        
    def __str__(self):
        return f"Cadastro(Nome: {self.nome}, Idade: {self.idade}, Telefone: {self.telefone}, Numero do ingresso: {self.numero_ingresso}) \n"
    
    def __repr__(self):
        return self.__str__()
            
            
    
def cadastrar():
    nome = input('Informe seu nome: ').strip()
    
    nascimento = int(input('Informe seu ano de nascimento: '))
    
    telefone = input('Informe seu número de telefone:  ')
    
    idade = 2026 - nascimento
    
    if len(cadeiras_disponiveis ) > 0:
            numeroIngresso = cadeiras_disponiveis[0]
            
    else:
        print("Não possui mais ingressos disponíveis ")
        return
    
    pessoa = Cadastro(nome= nome, idade= idade, telefone= telefone, numero_ingresso = numeroIngresso )
    
    clientes_cadastrados.append(pessoa)
    
    lugares_ocupados.append(numeroIngresso)
    
    cadeiras_disponiveis.remove(numeroIngresso)
    
    print(f'Pessoa cadastrada com sucesso! Seu ingresso é o de Nª {numeroIngresso}')
    
  
    
    
    
def Cancelar_cliente():
    nome_cliente_cancelado = input('Informe o nome do cliente que cancelou seu ingresso: ').strip()
    
    cliente_encontrado = None
    
    for cliente in clientes_cadastrados:
        
        if cliente.nome == nome_cliente_cancelado:
        
           cliente_encontrado = cliente
           break
               
    if cliente_encontrado is not None:
        ingresso_cancelado = int(input('Informe o número do ingresso que você deseja cancelar: ').strip())
        
        if ingresso_cancelado == cliente_encontrado.numero_ingresso:
            clientes_cadastrados.remove(cliente_encontrado)
            
            if ingresso_cancelado in lugares_ocupados:
                lugares_ocupados.remove(ingresso_cancelado)
                cadeiras_disponiveis.append(ingresso_cancelado)
                cadeiras_disponiveis.sort()
                
            print("Cliente e ingresso removidos com sucesso!")
        else:
            print('Erro: Este número de ingresso não pertence a este cliente!')
    else:
        print('Cliente não encontrado!')
            
def VisualizarLugares(*, lugares_ocupados):
    if len(lugares_ocupados) == 0:
        print('Todos os lugares estão disponíveis.')
        
    else:
        print(f'''Os lugares disponíveis são:
              {cadeiras_disponiveis}''')
        
def decoradora():
    print('=========================')
        
    
usuarioAdm = 'adm123'
senhaAdm = '1245'   
tentivas = 0 

while True:
    usuario_digitado = input('Informe o usuário: ')
    senha_digitada = input('Informe a senha digitada: ')
    
    if usuario_digitado == usuarioAdm and senha_digitada == senhaAdm:
        print(f'Bem vindo, {usuario_digitado}')
        
        while True:
            print('''Informe o que você deseja!
                  [01] Visualizar Lugares Disponíveis 
                  [02] Adicionar Cliente 
                  [03] Cancelar Cliente 
                  [04] Visualizar Clientes
                  [05] Lugares ocupados 
                  [06] Encerrar sistema ''')
            opcao = int(input('Informe a opção que você deseja '))
            
            match opcao:
                case 1:
                    
                    decoradora()
                    VisualizarLugares(lugares_ocupados= lugares_ocupados) 
                    decoradora()
                case 2:
                    
                     decoradora()
                     cadastrar()
                     decoradora()
                case 3:
                    
                    decoradora()
                    Cancelar_cliente()
                    decoradora()
                case 4:
                    
                    decoradora()
                    print(clientes_cadastrados)
                    decoradora()
                    
                case 5:
                    
                    decoradora()
                    print(lugares_ocupados)
                    decoradora()
                    
                case 6:
                    decoradora()
                    print(f'Até logo, {usuario_digitado}...')
                    decoradora()
                    exit()
                    
    
    
    
    else:
        print('Senha incorreta! Tente novamente.')
        tentivas += 1
        
        if tentivas == 3:
            print('Limite de tentativas atingiu seu máximo!')
            break 
    
    