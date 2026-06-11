nome = input("Digite seu nome: ")
saldo = float(input("Digite seu saldo: "))

aprovados = 0
total = 0

while saldo > 0:
    saque = float(input("Digite o valor do saque (0 para sair): "))

    if saque == 0:
        break

    elif saque < 0:
        print("Valor inválido!")

    elif saque > saldo:
        print("Saldo insuficiente!")

    else:
        saldo -= saque
        aprovados += 1
        total += saque
        print("Saque realizado com sucesso!")
        print(f"Saldo atual: R$ {saldo:.2f}")

print("Atendimento encerrado!")
print(f"Cliente: {nome}")
print(f"Saques aprovados: {aprovados}")
print(f"Total sacado: R$ {aprovados}")
print(f"Saldo final: R$ {total}")
    