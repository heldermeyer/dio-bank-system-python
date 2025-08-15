"""
sacar, depositar, extrato

depositar somente valores positivos
salvar movimentações

3 saques diários
limite de 500 por saque
verificar se existe saldo
salvar movimentações

listar todos os depósitos e saques
saldo atual

R$ xxx.xx
"""

menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
"""

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu).lower()

    if opcao == "d":
        valor = float(input("[Sistema] Digite o valor para depósito: "))
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R${valor:.2f}\n"
        else:
            print("[Sistema] Valor inválido!")
    elif opcao == "s":
        valor = float(input("[Sistema] Digite o valor para saque: "))

        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("[Sistema] Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite:
            print(f"[Sistema] Operação falhou! O valor do saque excede o limite de R$ {limite:.2f}.")

        elif excedeu_saques:
            print("[Sistema] Operação falhou! Número máximo de saques excedido.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1
            print("[Sistema]: Saque realizado com sucesso!")

        else:
            print("[Sistema]: Operação falhou! O valor informado é inválido.")
    elif opcao == "e":
        print("\n================ EXTRATO ================")
        print(f"{"Não foram realizadas movimentações!" if not extrato else extrato}")
        print(f"\nTotal: R${saldo:.2f}")
        print("="*43)
    elif opcao == "q":
        break
    else:
        print("[Sistema] Operação inválida!")