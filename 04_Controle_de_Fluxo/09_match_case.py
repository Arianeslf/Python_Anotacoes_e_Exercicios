# O match e o case permitem verificar padrões e executar diferentes blocos de código. Em situações simples, podem substituir vários if e elif, deixando o código mais organizado.


opcao = 2

match opcao:
    case 1:
        print("Cadastrar")
    case 2:
        print("Consultar")
    case 3:
        print("Excluir")
    case _:
        print("Opção inválida")


# Menu de um sistema bancário

print("=" * 40)
print("SISTEMA BANCÁRIO".center(40))
print("=" * 40)

print("[1] Consultar saldo")
print("[2] Depositar")
print("[3] Sacar")
print("[0] Sair")

escolha = int(input("Escolha uma opção: "))

match escolha:
    case 1:
        print(f"Você selecionou a opção Consultar saldo.")
    case 2:
        print(f"Você selecionou a opção Depositar.")
    case 3:
        print(f"Você selecionou a opção Sacar.")
    case 4:
        print(f"Você selecionou a opção Sair.")