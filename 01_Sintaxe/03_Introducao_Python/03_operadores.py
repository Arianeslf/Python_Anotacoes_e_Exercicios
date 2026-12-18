# Operadores são utilizados para realizar cálculos, comparações, atribuições e operações lógicas.

# -------------------- OPERADORES ARITMÉTICOS --------------------

variavel_x = 12
variavel_y = 11

print(f"Soma: {variavel_x + variavel_y}")
print(f"Diferença: {variavel_x - variavel_y}")
print(f"Divisão: {variavel_x / variavel_y:.2f}")
print(f"Divisão inteira: {variavel_x // variavel_y}")
print(f"Multiplicação: {variavel_x * variavel_y}")
print(f"Resto da divisão: {variavel_x % variavel_y}")
print(f"Potenciação: {variavel_x ** variavel_y}")


# -------------------- CÁLCULO DE MÉDIA --------------------

nota_1 = float(input("Digite sua primeira nota: "))
nota_2 = float(input("Digite sua segunda nota: "))
nota_3 = float(input("Digite sua terceira nota: "))

media = (nota_1 + nota_2 + nota_3) / 3

print(f"A média das três notas é {media:.2f}")


# -------------------- PORCENTAGEM --------------------

valor_carro = float(input("Digite o valor do carro: "))
desconto = valor_carro * (15 / 100)
valor_final = valor_carro - desconto

print(f"Valor original: R$ {valor_carro:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor com 15% de desconto: R$ {valor_final:.2f}")


# -------------------- OPERADORES DE ATRIBUIÇÃO --------------------

estoque = 100

estoque += 30
print(f"Estoque atualizado: {estoque} produtos")

estoque -= 20
print(f"Estoque atualizado: {estoque} produtos")

estoque *= 2
print(f"Estoque atualizado: {estoque} produtos")

estoque //= 2
print(f"Estoque atualizado: {estoque} produtos")


# -------------------- OPERADORES DE COMPARAÇÃO --------------------

x = 10
y = 20

print(f"Igual: {x == y}")
print(f"Diferente: {x != y}")
print(f"Maior: {x > y}")
print(f"Menor: {x < y}")
print(f"Maior ou igual: {x >= y}")
print(f"Menor ou igual: {x <= y}")


# -------------------- OPERADORES LÓGICOS --------------------

idade = 19
cadastro_ativo = True
bloqueado = False

acesso = idade >= 18 and cadastro_ativo and not bloqueado

print(f"Acesso permitido: {acesso}")
print(f"Cadastro ativo ou bloqueado: {cadastro_ativo or bloqueado}")
print(f"Cadastro não bloqueado: {not bloqueado}")


# -------------------- OPERADORES COM STRINGS --------------------

nome = input("Qual é seu nome? ")

print("Seja bem-vindo, " + nome)

print("=" * 30)
print("CADASTRO".center(30))
print("=" * 30)

nome_usuario = input("Digite seu nome completo: ").strip().title()
idade_usuario = int(input("Digite sua idade: "))
altura_usuario = float(input("Digite sua altura: "))
peso_usuario = float(input("Digite seu peso: "))

print("=" * 30)
print("SEU REGISTRO".center(30))
print("=" * 30)

print(f"Nome cadastrado: {nome_usuario}")
print(f"Idade: {idade_usuario} anos")
print(f"Altura: {altura_usuario:.2f} m")
print(f"Peso: {peso_usuario:.2f} kg")


# -------------------- OPERADORES DE PERTENCIMENTO --------------------

email = "usuario@gmail.com"

print(f"Contém @: {'@' in email}")
print(f"Não contém espaços: {' ' not in email}")


# -------------------- DIFERENÇA ENTRE IDADES --------------------

print("=" * 30)
print("DIFERENÇA ENTRE IDADES".center(30))
print("=" * 30)

idade_1 = int(input("Digite a primeira idade: "))
idade_2 = int(input("Digite a segunda idade: "))

diferenca = abs(idade_1 - idade_2)

print(f"A diferença entre as idades é de {diferenca} anos.")