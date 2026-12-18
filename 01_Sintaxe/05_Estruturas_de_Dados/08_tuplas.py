# Tuplas armazenam vários valores de maneira ordenada e imutável.
# Não permitem alterar seus elementos diretamente após a criação.
# São representadas normalmente por parênteses ().

# count() - Conta ocorrências de um elemento.
# index() - Retorna a posição de um elemento.


nomes = ("Ariane", "Julia", "Mariana")

print(nomes)
print(nomes[0])
print(nomes[-1])
print(len(nomes))


numeros = (10, 20, 10, 30, 40)

print(numeros.count(10))
print(numeros.index(30))


for numero in numeros:
    print(numero)


cliente = ("Ariane", 23, 1.65)

nome, idade, altura = cliente

print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Altura: {altura}")


numeros = (10, 20, 30, 40, 50)

print(numeros[1:4])
print(sum(numeros))
print(max(numeros))
print(min(numeros))


lista = list(numeros)

lista.append(60)

numeros = tuple(lista)

print(numeros)