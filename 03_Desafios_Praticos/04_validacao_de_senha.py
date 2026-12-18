
senha = "17232"
tentativas = 0

while True:
    cadastro_senha = input("Digite sua senha: ")

    if cadastro_senha == senha:
        print("Acesso permitido!")
        break

    else:
        tentativas += 1

        print("Senha incorreta!")
        print(f"Tentativas restantes: {3 - tentativas}")

    if tentativas == 3:
        print("Acesso bloqueado!")
        break