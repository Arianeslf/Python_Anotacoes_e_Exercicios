
saldo = 0

while True:
    print("=" * 30)
    print("SISTEMA BANCÁRIO".center(30))
    print("=" * 30)

    print("1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")

    opcao = input("Digite uma opção: ")

    match opcao:
        case "1":
            print(f"Seu saldo é de R$ {saldo:.2f}")

        case "2":
            deposito = float(input("Digite o valor do depósito: "))

            if deposito > 0:
                saldo += deposito
                print("Depósito realizado!")
            else:
                print("Valor inválido")

        case "3":
            saque = float(input("Digite o valor do saque: "))

            if saque > 0 and saque <= saldo:
                saldo -= saque
                print("Saque realizado!")
            else:
                print("Saldo insuficiente ou valor inválido")

        case "4":
            print("Sistema encerrado")
            break

        case _:
            print("Opção inválida")