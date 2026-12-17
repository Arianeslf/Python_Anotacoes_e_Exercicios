
print("=" * 40)
print("SISTEMA DE CADASTRO".center(40))
print("=" * 40)

nome = input("Digite seu nome completo: ").strip().title()

while not nome.replace(" ", "").isalpha():
    print("Erro: nome inválido")
    nome = input("Digite seu nome novamente: ").strip().title()


idade = int(input("Digite sua idade: "))

while idade < 0 or idade > 120:
    print("Idade inválida")
    idade = int(input("Digite sua idade novamente: "))


altura = float(input("Digite sua altura: "))
peso = float(input("Digite seu peso: "))


cadastro = {
    "nome": nome,
    "idade": idade,
    "altura": altura,
    "peso": peso
}


print("=" * 40)
print("DADOS CADASTRADOS".center(40))
print("=" * 40)

for chave, valor in cadastro.items():
    print(f"{chave}: {valor}")

print("Cadastro realizado com sucesso!")