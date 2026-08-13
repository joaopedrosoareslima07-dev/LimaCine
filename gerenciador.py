import tkinter as tk
from tkinter import messagebox

cadeiras_disponiveis = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lugares_ocupados = []
clientes_cadastrados = []


class Cadastro:
    def __init__(self, nome, idade, telefone, numero_ingresso):
        self.nome = nome
        self.idade = idade
        self.telefone = telefone
        self.numero_ingresso = numero_ingresso

    def __str__(self):
        return f"Cadastro(Nome: {self.nome}, Idade: {self.idade}, Telefone: {self.telefone}, Numero do ingresso: {self.numero_ingresso}) \n"

    def __repr__(self):
        return self.__str__()


def cadastrar(nome, nascimento, telefone):
    nome = nome.strip()
    nascimento = int(nascimento)
    telefone = telefone.strip()

    idade = 2026 - nascimento

    if len(cadeiras_disponiveis) > 0:
        numeroIngresso = cadeiras_disponiveis[0]
    else:
        raise Exception("Não possui mais ingressos disponíveis")

    pessoa = Cadastro(nome=nome, idade=idade, telefone=telefone, numero_ingresso=numeroIngresso)
    clientes_cadastrados.append(pessoa)
    lugares_ocupados.append(numeroIngresso)
    cadeiras_disponiveis.remove(numeroIngresso)
    return pessoa


def Cancelar_cliente(nome_cliente_cancelado, ingresso_cancelado):
    nome_cliente_cancelado = nome_cliente_cancelado.strip()
    ingresso_cancelado = int(ingresso_cancelado)

    cliente_encontrado = None

    for cliente in clientes_cadastrados:
        if cliente.nome == nome_cliente_cancelado:
            cliente_encontrado = cliente
            break

    if cliente_encontrado is not None:
        if ingresso_cancelado == cliente_encontrado.numero_ingresso:
            clientes_cadastrados.remove(cliente_encontrado)

            if ingresso_cancelado in lugares_ocupados:
                lugares_ocupados.remove(ingresso_cancelado)
                cadeiras_disponiveis.append(ingresso_cancelado)
                cadeiras_disponiveis.sort()

            return True
        else:
            raise Exception('Erro: Este número de ingresso não pertence a este cliente!')
    else:
        raise Exception('Cliente não encontrado!')


def VisualizarLugares(*, lugares_ocupados):
    if len(lugares_ocupados) == 0:
        return 'Todos os lugares estão disponíveis.'
    return f'Os lugares disponíveis são:\n{cadeiras_disponiveis}'


def decoradora():
    print('=========================')


usuarioAdm = 'adm123'
senhaAdm = '1245'
tentivas = 0


class InterfaceCinema:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Lima Cine')
        self.root.geometry('780x620')
        self.root.configure(bg='#f7f7f7')
        self.root.resizable(False, False)
        self.criar_tela_login()

    def criar_tela_login(self):
        self.frame_login = tk.Frame(self.root, bg='#f7f7f7')
        self.frame_login.pack(expand=True)

        tk.Label(self.frame_login, text='Lima Cine', font=('Segoe UI', 22, 'bold'), bg='#f7f7f7').pack(pady=(0, 20))
        tk.Label(self.frame_login, text='Usuário', bg='#f7f7f7', font=('Segoe UI', 10)).pack()
        self.usuario_entry = tk.Entry(self.frame_login, width=30)
        self.usuario_entry.pack(pady=5)

        tk.Label(self.frame_login, text='Senha', bg='#f7f7f7', font=('Segoe UI', 10)).pack()
        self.senha_entry = tk.Entry(self.frame_login, show='*', width=30)
        self.senha_entry.pack(pady=5)

        tk.Button(self.frame_login, text='Entrar', command=self.validar_login, width=22, bg='#2e7d32', fg='white', bd=0, pady=6).pack(pady=15)

    def validar_login(self):
        usuario_digitado = self.usuario_entry.get()
        senha_digitada = self.senha_entry.get()

        if usuario_digitado == usuarioAdm and senha_digitada == senhaAdm:
            self.frame_login.destroy()
            self.criar_tela_principal()
        else:
            messagebox.showerror('Erro', 'Usuário ou senha incorretos')

    def criar_tela_principal(self):
        self.frame_principal = tk.Frame(self.root, bg='#f7f7f7')
        self.frame_principal.pack(expand=True, fill='both', padx=24, pady=24)

        tk.Label(self.frame_principal, text='Gerenciamento de Cinema', font=('Segoe UI', 18, 'bold'), bg='#f7f7f7').pack(pady=(0, 16))

        self.frame_botoes = tk.Frame(self.frame_principal, bg='#f7f7f7')
        self.frame_botoes.pack(pady=8)

        tk.Button(self.frame_botoes, text='Cadastrar Cliente', width=22, command=self.abrir_cadastro, bg='#1976d2', fg='white', bd=0, pady=6).grid(row=0, column=0, padx=6, pady=6)
        tk.Button(self.frame_botoes, text='Cancelar Cliente', width=22, command=self.abrir_cancelamento, bg='#fb8c00', fg='white', bd=0, pady=6).grid(row=0, column=1, padx=6, pady=6)
        tk.Button(self.frame_botoes, text='Ver Lugares Ocupados', width=22, command=self.ver_lugares_ocupados, bg='#8e24aa', fg='white', bd=0, pady=6).grid(row=1, column=0, padx=6, pady=6)
        tk.Button(self.frame_botoes, text='Ver Clientes', width=22, command=self.ver_clientes, bg='#455a64', fg='white', bd=0, pady=6).grid(row=1, column=1, padx=6, pady=6)

        tk.Label(self.frame_principal, text='Mapa das 10 cadeiras', font=('Segoe UI', 12, 'bold'), bg='#f7f7f7').pack(pady=(18, 10))

        self.frame_cadeiras = tk.Frame(self.frame_principal, bg='#f7f7f7')
        self.frame_cadeiras.pack()

        self.botoes_cadeiras = []
        for cadeira in range(1, 11):
            btn = tk.Button(self.frame_cadeiras, text=f'Cadeira {cadeira}', width=12, height=2, bg='#2ecc71', fg='white', bd=0)
            btn.pack(side='left', padx=5, pady=5)
            self.botoes_cadeiras.append(btn)

        self.atualizar_cadeiras()

    def atualizar_cadeiras(self):
        for indice, botao in enumerate(self.botoes_cadeiras, start=1):
            if indice in lugares_ocupados:
                botao.config(bg='#e74c3c', text=f'Cadeira {indice}\nOcupada')
            else:
                botao.config(bg='#2ecc71', text=f'Cadeira {indice}\nLivre')

    def abrir_cadastro(self):
        janela = tk.Toplevel(self.root)
        janela.title('Cadastrar Cliente')
        janela.geometry('320x240')
        janela.configure(bg='#f7f7f7')

        tk.Label(janela, text='Nome', bg='#f7f7f7').pack(pady=(10, 2))
        nome_entry = tk.Entry(janela, width=30)
        nome_entry.pack()

        tk.Label(janela, text='Ano de nascimento', bg='#f7f7f7').pack(pady=(8, 2))
        nascimento_entry = tk.Entry(janela, width=30)
        nascimento_entry.pack()

        tk.Label(janela, text='Telefone', bg='#f7f7f7').pack(pady=(8, 2))
        telefone_entry = tk.Entry(janela, width=30)
        telefone_entry.pack()

        def salvar():
            try:
                pessoa = cadastrar(nome_entry.get(), nascimento_entry.get(), telefone_entry.get())
                self.atualizar_cadeiras()
                messagebox.showinfo('Sucesso', f'Cliente cadastrado com sucesso!\nIngresso: {pessoa.numero_ingresso}')
                janela.destroy()
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        tk.Button(janela, text='Salvar', command=salvar, bg='#1976d2', fg='white', bd=0, pady=6).pack(pady=12)

    def abrir_cancelamento(self):
        janela = tk.Toplevel(self.root)
        janela.title('Cancelar Cliente')
        janela.geometry('320x220')
        janela.configure(bg='#f7f7f7')

        tk.Label(janela, text='Nome do cliente', bg='#f7f7f7').pack(pady=(10, 2))
        nome_entry = tk.Entry(janela, width=30)
        nome_entry.pack()

        tk.Label(janela, text='Número do ingresso', bg='#f7f7f7').pack(pady=(8, 2))
        ingresso_entry = tk.Entry(janela, width=30)
        ingresso_entry.pack()

        def cancelar():
            try:
                Cancelar_cliente(nome_entry.get(), ingresso_entry.get())
                self.atualizar_cadeiras()
                messagebox.showinfo('Sucesso', 'Cliente removido com sucesso!')
                janela.destroy()
            except Exception as e:
                messagebox.showerror('Erro', str(e))

        tk.Button(janela, text='Cancelar', command=cancelar, bg='#fb8c00', fg='white', bd=0, pady=6).pack(pady=12)

    def ver_lugares_ocupados(self):
        messagebox.showinfo('Lugares ocupados', VisualizarLugares(lugares_ocupados=lugares_ocupados))

    def ver_clientes(self):
        if not clientes_cadastrados:
            messagebox.showinfo('Clientes cadastrados', 'Nenhum cliente cadastrado.')
        else:
            texto = '\n'.join(str(cliente) for cliente in clientes_cadastrados)
            messagebox.showinfo('Clientes cadastrados', texto)

    def iniciar(self):
        self.root.mainloop()


interface = InterfaceCinema()
interface.iniciar()
    
    