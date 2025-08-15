"""
separar em funções:

saque (keyword only: saldo, valor, extrato, limite, numero_saques, limite_saques) - retorno saldo e extrato
depósito (positional only: saldo, valor, extrato)
extrato (pos e key: posicionais: saldo. nomeados: extrato)
cadastrar usuário (cliente: nome, data nascimento, cpf, endereco)
cadastrar conta (vincular com o usuário. agencia, numero da conta e usuario)
para vincular um usuario a uma conta, filtre a lista de usuários buscando o cpf
"""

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

def depositar(saldo, valor, extrato,/):
        if valor > 0:
            saldo += valor
            extrato.append(f"Depósito:\tR${valor:.2f}")
            print(f"[Sistema] Depósito no valor de R${valor:.2f} realizado com sucesso!")
        else:
            print("[Sistema] Valor inválido!")

        return saldo, extrato

def sacar(*,saldo, valor, extrato, limite, numero_saques, limite_saques):

        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= limite_saques

        if excedeu_saldo:
            print("[Sistema] Operação falhou! Você não tem saldo suficiente.")
        elif excedeu_limite:
            print(f"[Sistema] Operação falhou! O valor do saque excede o limite de R$ {limite:.2f}.")
        elif excedeu_saques:
            print("[Sistema] Operação falhou! Número máximo de saques excedido.")
        elif valor > 0:
            saldo -= valor
            extrato.append(f"Saque:\t\tR${valor:.2f}")
            numero_saques += 1
            print(f"[Sistema] Saque no valor de {valor:.2f} realizado com sucesso!")
        else:
            print("[Sistema] Operação falhou! O valor informado é inválido.")

        return saldo, extrato, numero_saques

def visualizar_extrato(saldo,/,*,extrato):
    print("\n================ EXTRATO ================")
    if not extrato:
        print("Não foram realizadas movimentações!")
    else:
        for operacao in extrato:
            print(operacao)
    
    print(f"\nTotal: R${saldo:.2f}")
    print("="*43)

def cadastrar_novo_usuario(usuarios):
    cpf = str(input("[Sistema] Informe o CPF: "))
    usuario = filtrar_usuarios(cpf, usuarios)
    
    if usuario:
        print("[Sistema] Já existe um usuário cadastrado com esse CPF!")
        return
    
    nome = str(input("[Sistema] Informe o nome: "))
    data_nascimento = str(input("[Sistema] Informe a data de nascimento: "))
    endereco = str(input("[Sistema] Informe o endereco: "))

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})
    print("[Sistema] O usuário foi criado com sucesso!")

def cadastrar_conta_corrente(agencia, numero_conta, usuarios, contas):
    cpf = str(input("[Sistema] Informe o cpf: "))
    usuario = filtrar_usuarios(cpf, usuarios)

    if not usuario:
        print("[Sistema] Esse usuário não existe!")
        return
    
    contas.append({"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario})
    print("[Sistema] Conta Corrente criada com sucesso!")

def listar_contas(contas):

    print(f"{"="*12} CONTAS {"="*12}")
    for conta in contas:
        print(f"\nUsuário: {conta["usuario"]["nome"]}")
        print(f"C/C: {conta["numero_conta"]}")
        print(f"Agência: {conta["agencia"]}")
        print(f"{"="*32}")

def filtrar_usuarios(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def main():
    usuarios = []
    contas = []
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = []
    numero_saques = 0
    LIMITE_SAQUES = 3

    while True:
        opcao = menu().lower()

        if opcao == "d": # OK
            valor = float(input("[Sistema] Digite o valor para depósito: "))
            saldo, extrato = depositar(saldo, valor, extrato)
        elif opcao == "s":
            valor = float(input("[Sistema] Digite o valor para saque: "))
            saldo, extrato, numero_saques = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES
            )
        elif opcao == "e":
            visualizar_extrato(saldo, extrato=extrato)
        elif opcao == "nu": # OK
            cadastrar_novo_usuario(usuarios)
        elif opcao == "nc": # OK
            numero_conta = len(contas) + 1
            cadastrar_conta_corrente(AGENCIA, numero_conta, usuarios, contas)
        elif opcao == "lc": # OK
            listar_contas(contas) 
        elif opcao == "q": # OK
            break
        else:
            print("[Sistema] Opção inválida!")

main()