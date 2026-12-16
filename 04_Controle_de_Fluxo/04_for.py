# O for é uma estrutura de repetição utilizada para percorrer elementos de uma sequência, como strings, listas, tuplas e dicionários.


modulos = "Python"

for letra in modulos:
    print(letra)


nomes = ["ana", "julia", "Anaju"]

for nome in nomes:
    print(nome)


# for	                                            while
# Percorre elementos de uma sequência.	            Repete enquanto uma condição for verdadeira.
# Avança automaticamente pelos elementos.	        Geralmente exige controlar a condição manualmente.
# Muito utilizado no processamento de dados.	    Muito utilizado em validações e menus.


registro = input("Digite seu nome: ").strip().title()


for letra in registro:
    print(letra.upper())


numeros = [1, 2, 3, 4, 5]
soma = 0

for numero in numeros:
    print(numero)

for numero in numeros:
    dobro = numero * 2
    print(dobro)

for numero in numeros:
    soma += numero
    print(soma)