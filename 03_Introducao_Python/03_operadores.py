variavel_x = 12
variavel_y = 11

soma = variavel_x + variavel_y

print(soma)

print(f"a soma dessas duas variaveis é {variavel_y + variavel_x}")
print(f"a diferença dessas duas variaveis é {abs(variavel_y - variavel_x)}")
print(f"a divisão dessas duas variaveis é {variavel_y / variavel_x}")
print(f"a divisão inteira dessas duas variaveis é {variavel_y // variavel_x}")
print(f"a multiplicação dessas duas variaveis é {variavel_y * variavel_x}")
print(f"O resto dessas duas variaveis é {variavel_y % variavel_x}")
print(f"a potenciação dessas duas variaveis é {variavel_y ** variavel_x}")

nota_f = float(input("Digite a sua primeira nota: "))
nota_s = float(input("Digite a sua segunda nota: "))
nota_t = float(input("Digite a sua terceira nota: "))
soma_m = nota_f + nota_s + nota_t 

print(f"A media da 3 notas é {soma_m / 3:.2f}")


# Desconto de 15%

valor_carro = float(input("Digite o valor do carro: "))
porcentagem = valor_carro * ( 15 /100)

print(f"O valor do carro era {valor_carro} e com os 15% d desconto ficou {valor_carro - porcentagem}")



# operadores de atribuição

estoque = 100

estoque += 30

print(f"O estoque foi atualizado para {estoque} produtos")

estoque -= 20

print(f"O estoque foi atualizado para {estoque} produtos")


estoque *= 2

print(f"O estoque foi atualizado para {estoque} produtos")

estoque //= 2

print(f"O estoque foi atualizado para {estoque} produtos")


# Acesso ao sistema

idade = 19
cadastro_ativo = True
bloqueado = False

print(f"{idade >=18 and cadastro_ativo and not bloqueado}")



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




