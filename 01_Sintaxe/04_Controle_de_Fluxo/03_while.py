# O while é uma estrutura de repetição que executa um bloco de código enquanto uma condição for verdadeira.
# O while True cria um laço contínuo, que pode ser interrompido pelo break.


print("=" * 40)
print("SISTEMA DE CADASTRO".center(40))
print("=" * 40)

nome = input("Qual é seu nome? ").strip()

while not nome.replace(" ", "").isalpha():
    if nome == "":
        print("Erro: o nome não pode estar vazio.")
    else:
        print("Erro: o nome deve conter apenas letras.")

    nome = input("Digite seu nome novamente: ").strip()

print(f"Seja bem-vindo, {nome.title()}!")


print("=" * 40)
print("CADASTRO PESSOAL".center(40))
print("=" * 40)

registro = input("Digite seu nome completo: ").strip()

while not registro.replace(" ", "").isalpha():
    if registro == "":
        print("Erro: o nome não pode estar vazio.")
    else:
        print("Erro: o nome deve conter apenas letras.")

    registro = input("Digite seu nome novamente: ").strip()


while True:
    try:
        idade = int(input("Digite sua idade: "))

        if idade < 0 or idade > 120:
            print("Erro: a idade deve estar entre 0 e 120 anos.")
        else:
            break

    except ValueError:
        print("Erro: digite um número inteiro.")


while True:
    try:
        altura = float(input("Digite sua altura: ").replace(",", "."))

        if not 0 < altura <= 3:
            print("Erro: a altura deve ser maior que 0 e até 3 metros.")
        else:
            break

    except ValueError:
        print("Erro: digite um valor numérico válido.")


while True:
    try:
        peso = float(input("Digite seu peso: ").replace(",", "."))

        if not 0 < peso < float("inf"):
            print("Erro: o peso deve ser um valor positivo e finito.")
        else:
            break

    except ValueError:
        print("Erro: digite um valor numérico válido.")


print("Cadastro realizado com sucesso!")


print("=" * 40)
print("DADOS CADASTRADOS".center(40))
print("=" * 40)

cadastro = {
    "nome": registro,
    "idade": idade,
    "altura": altura,
    "peso": peso
}

print(f"Nome: {cadastro['nome'].title()}\n"
      f"Idade: {cadastro['idade']} anos\n"
      f"Altura: {cadastro['altura']:.2f} m\n"
      f"Peso: {cadastro['peso']:.2f} kg")