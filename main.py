nome = input("Qual é seu nome? ")
print("Seja Bem-Vindo " + nome)

print("=" * 20)

print("Cadastra-se")

print("=" * 20)

nome_usuario = input("Digite seu nome completo: ")
idade_usuario = input("Digite sua idade: ")
altura_usuario = input("Digite sua altura: ")
peso_usuario = input("Digite seu peso: ")

print("=" * 20)

print("Seu registro: ")

print("=" * 20)
print("Nome cadastrado: " +  nome_usuario)
print("Idade: " + idade_usuario)
print("Altura: " + altura_usuario)
print("Peso: " + peso_usuario)

print("=" * 20)

print("Diferença entre as idades:")

print("=" * 20)


idade_first = int(input("Digite a primeira idade: "))
idade_second = int(input("Digite a segunda idade: "))

diferença = abs(idade_first - idade_second)

print(f"A diferença entre as idades é de {diferença} anos.")