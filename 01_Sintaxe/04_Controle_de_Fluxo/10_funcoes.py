# Uma função é um bloco de código reutilizável que executa uma determinada tarefa. Ela permite evitar repetições e facilita a organização e a manutenção do programa.
# Para definir uma função, utilizamos a palavra-chave def.

def saudacao():
    print("Seja bem-vindo ao sistema!")


def sistema_cadastro():
        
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
        case _:
            print(f"Você selecionou a opção Sair.")

sistema_cadastro() #isso chama a função 