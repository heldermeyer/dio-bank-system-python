"""
separar em funções:

saque (keyword only: saldo, valor, extrato, limite, numero_saques, limite_saques) - retorno saldo e extrato
depósito (positional only: saldo, valor, extrato)
extrato (pos e key: posicionais: saldo. nomeados: extrato)
cadastrar usuário (cliente: nome, data nascimento, cpf, endereco)
cadastrar conta (vincular com o usuário. agencia, numero da conta e usuario)
para vincular um usuario a uma conta, filtre a lista de usuários buscando o cpf
"""

from datetime import datetime
from abc import ABC, abstractclassmethod, abstractproperty

class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)

class PessoaFisica(Cliente):
    def __init__(self, endereco, cpf, nome, data_nascimento):
        super().__init__(endereco)
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento

class Conta:
    def __init__(self, numero: int, cliente: Cliente):
        self._saldo = 0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente
        self._historico = Historico()

    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return self._saldo
    
    @property
    def numero(self):
        return self._numero
    
    @property
    def agencia(self):
        return self._agencia
    
    @property
    def cliente(self):
        return self._cliente
    
    @property
    def historico(self):
        return self._historico
    
    def sacar(self, valor: float):
        excedeu_saldo = valor > self.saldo

        if excedeu_saldo:
            print("[Sistema] Você não tem saldo suficiente!")
        elif valor > 0:
            self._saldo -= valor
            print(f"[Sistema] Saque no valor de R${valor:.2f} realizado com sucesso!")
            return True
        else:
            print("[Sistema] O valor informado é inválido!")
        return False
    
    def depositar(self, valor: float):
        if valor > 0:
            self._saldo += valor
            print(f"[Sistema] Depósito no valor de R${valor:.2f} realizado com sucesso!")
        else:
            print("[Sistema] Valor inválido!")
            return False
        return True

class ContaCorrente(Conta):
    def __init__(self, numero: int, cliente: Cliente, limite: float=500, limite_saques: int=3):
        super().__init__(numero, cliente)
        self._limite = limite
        self._limite_saques = limite_saques

    def sacar(self, valor):
        numero_saques = len([transacao for transacao in self.historico.transacoes if transacao["tipo"] == Saque.__name__])
        excedeu_limite = valor > self._limite
        excedeu_saques = numero_saques >= self._limite_saques

        if excedeu_limite:
            print(f"[Sistema] O valor do saque excede o limite de R$ {self._limite:.2f}.")
            return False
        elif excedeu_saques:
            print("[Sistema] Número máximo de saques excedido.")
            return False
        else:
            return super().sacar(valor)

    def __str__(self):
        return f"""
        Agência:\t {self.agencia}
        C/C:\t\t {self.numero}
        Titular:\t {self.cliente.nome}
        """ 

class Historico:
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self):
        return self._transacoes
    
    def adicionar_transacao(self, transacao):
        self._transacoes.append({
                "tipo": transacao.__class__.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            })

class Transacao(ABC):
    @property
    @abstractproperty
    def valor(self):
        pass

    @abstractclassmethod
    def registrar(self, conta):
        pass

class Deposito(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor
    
    def registrar(self, conta):
        sucesso_transacao = conta.depositar(self.valor)

        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)

class Saque(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor
    
    def registrar(self, conta):
        sucesso_transacao = conta.sacar(self.valor)

        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)

def menu():
    menu = f"""
{"="*13} MENU {"="*13}
[d]\t Depositar
[s]\t Sacar
[e]\t Extrato
[nu]\t Novo usuário
[nc]\t Nova conta
[lc]\t Listar contas
[q]\t Sair
{"="*32}\n
"""
    return input(menu)

def filtrar_clientes(cpf, clientes):
    clientes_filtrados = [cliente for cliente in clientes if cliente.cpf == cpf]
    return clientes_filtrados[0] if clientes_filtrados else None

def recuperar_conta_cliente(cliente):
    
    if len(cliente.contas) == 1:
        return cliente.contas[0]
    elif len(cliente.contas) > 1:
        print("[Sistema] Esse cliente possui múltiplas contas: ")

        for conta in cliente.contas:
            print(conta)

        conta_selecionada = int(input("Escolha a conta desejada: "))

        if 1 <= conta_selecionada <= len(cliente.contas):
            return cliente.contas[conta_selecionada - 1]
        else:
            print("[Sistema] Não existe conta com esse número!")
    else:
        return
    
def depositar(clientes):
    cpf = str(input("[Sistema] Informe o CPF: "))
    cliente = filtrar_clientes(cpf, clientes)

    if not cliente:
        print("[Sistema] Esse usuário não está cadastrado!")
        return
    
    conta = recuperar_conta_cliente(cliente)

    if not conta:
        print("[Sistema] Esse cliente não possui contas!")
        return
    
    valor = float(input("[Sistema] Informe o valor para depósito: "))
    transacao = Deposito(valor)

    cliente.realizar_transacao(conta, transacao)

def sacar(clientes):
    cpf = str(input("Informe o CPF: "))
    cliente = filtrar_clientes(cpf, clientes)

    if not cliente:
        print("[Sistema] Esse usuário não está cadastrado!")
        return
    
    conta = recuperar_conta_cliente(cliente)

    if not conta:
        print("[Sistema] Esse cliente não possui contas!")
        return
    
    valor = float(input("[Sistema] Informe o valor para saque: "))
    transacao = Saque(valor)

    cliente.realizar_transacao(conta, transacao)

def visualizar_extrato(clientes):
    cpf = str(input("[Sistema] Informe o CPF: "))
    cliente = filtrar_clientes(cpf, clientes)

    if not cliente:
        print("[Sistema] Esse usuário não está cadastrado!")
        return
    
    conta = recuperar_conta_cliente(cliente)

    if not conta:
        print("[Sistema] Esse cliente não possui contas!")
        return
    
    extrato = ""
    for transacao in conta.historico.transacoes:
        extrato += f"\n{transacao["data"]} | {transacao["tipo"]}: R$ {transacao["valor"]:.2f}"
    print("\n================= EXTRATO =================")
    if not extrato:
        print("Não foram realizadas movimentações!")
    else:
        print(extrato)

    print(f"\nTotal: R${conta.saldo:.2f}")
    print("="*43)

def cadastrar_novo_cliente(clientes):
    cpf = str(input("[Sistema] Informe o CPF: "))
    cliente = filtrar_clientes(cpf, clientes)

    if cliente:
        print("[Sistema] Já existe um usuário cadastrado com esse CPF!")
        return

    nome = str(input("[Sistema] Informe o nome: "))
    data_nascimento = str(input("[Sistema] Informe a data de nascimento: "))
    endereco = str(input("[Sistema] Informe o endereco: "))

    cliente = PessoaFisica(nome=nome, cpf=cpf, data_nascimento=data_nascimento, endereco=endereco)
    clientes.append(cliente)
    print("[Sistema] O cliente foi cadastrado com sucesso!")

def cadastrar_conta_corrente(numero_conta, clientes, contas):
    cpf = str(input("[Sistema] Informe o cpf: "))
    cliente = filtrar_clientes(cpf, clientes)

    if not cliente:
        print("[Sistema] Esse usuário não está cadastrado!")
        return

    conta = ContaCorrente.nova_conta(cliente=cliente, numero=numero_conta)
    cliente.adicionar_conta(conta)
    contas.append(conta)
    print("[Sistema] Conta Corrente criada com sucesso!")

def listar_contas(contas):

    print(f"{"="*12} CONTAS {"="*12}")
    for conta in contas:
        print(f"{conta}")
        print(f"{"="*32}")

def main():
    clientes = []
    contas = []

    while True:
        opcao = menu().lower()

        if opcao == "d": # OK
            depositar(clientes)
        elif opcao == "s":
            sacar(clientes)
        elif opcao == "e": # OK
            visualizar_extrato(clientes)
        elif opcao == "nu": # OK
            cadastrar_novo_cliente(clientes)
        elif opcao == "nc": # OK
            numero_conta = len(contas) + 1
            cadastrar_conta_corrente(numero_conta, clientes, contas)
        elif opcao == "lc": # OK
            listar_contas(contas)
        elif opcao == "q": # OK
            print("[Sistema] Encerrando...")
            break
        else:
            print("[Sistema] Opção inválida!")

if __name__ == "__main__":
    main()