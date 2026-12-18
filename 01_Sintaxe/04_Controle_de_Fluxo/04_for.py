# O for é uma estrutura de repetição utilizada para percorrer elementos de strings, listas, tuplas, dicionários e outros objetos iteráveis.

# FOR                                      WHILE
# Percorre elementos de um iterável.        Repete enquanto uma condição for verdadeira.
# Avança automaticamente pelos elementos.  Geralmente exige controlar a condição manualmente.
# Utilizado no processamento de dados.     Utilizado em validações e menus.


modulos = "Python"

for letra in modulos:
    print(letra)


nomes = ["Ana", "Julia", "Anaju"]

for nome in nomes:
    print(nome)


registro = input("Digite seu nome: ").strip().title()

for letra in registro:
    print(letra.upper())


numeros = [1, 2, 3, 4, 5]

for numero in numeros:
    print(numero)


for numero in numeros:
    dobro = numero * 2
    print(f"Número: {numero} | Dobro: {dobro}")


soma = 0

for numero in numeros:
    soma += numero
    print(f"Soma acumulada: {soma}")

print(f"Soma total: {soma}")


media = soma / len(numeros)

print(f"Média dos números: {media:.2f}")