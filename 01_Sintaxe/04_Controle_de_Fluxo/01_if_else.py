# O if e o else são estruturas condicionais utilizadas para tomar decisões.
# if: executa um bloco de código quando a condição é verdadeira.
# else: executa um bloco de código quando a condição é falsa.


idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Maior de idade")
else:
    print("Menor de idade")


nota = float(input("Digite sua nota: "))

if nota >= 6:
    print("Aprovado")
else:
    print("Reprovado")


numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print("Número par")
else:
    print("Número ímpar")


estoque = 30

if estoque > 0:
    print(f"Produto disponível: {estoque} unidades")
else:
    print("Produto indisponível")


vendas = 1500
meta = 1000

if vendas >= meta:
    print("Meta de vendas atingida")
else:
    print("Meta de vendas não atingida")

