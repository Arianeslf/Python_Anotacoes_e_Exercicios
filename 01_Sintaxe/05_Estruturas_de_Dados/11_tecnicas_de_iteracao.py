# Técnicas de iteração permitem percorrer estruturas de dados.

# enumerate() - Retorna a posição e o elemento.
# zip() - Combina elementos de diferentes listas.
# sorted() - Ordena os elementos.
# reversed() - Percorre na ordem inversa.
# items() - Percorre chaves e valores.


nomes = ["Ana", "Julia", "Mariana"]

for indice, nome in enumerate(nomes):
    print(indice, nome)


for indice, nome in enumerate(nomes, start=1):
    print(f"{indice} - {nome}")


idades = [23, 25, 30]

for nome, idade in zip(nomes, idades):
    print(f"Nome: {nome} | Idade: {idade}")


numeros = [5, 3, 1, 4, 2]

for numero in sorted(numeros):
    print(numero)


for numero in reversed(numeros):
    print(numero)


pessoa = {
    "nome": "Ana",
    "idade": 23
}

for chave, valor in pessoa.items():
    print(chave, valor)