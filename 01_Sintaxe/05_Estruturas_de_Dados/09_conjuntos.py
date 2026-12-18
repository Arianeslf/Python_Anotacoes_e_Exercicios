# Conjuntos (set) armazenam elementos únicos e não possuem ordem garantida.
# São muito utilizados para remover duplicidades e comparar dados.

# add()                  - Adiciona um elemento.
# update()               - Adiciona vários elementos.
# remove()               - Remove um elemento.
# discard()              - Remove sem gerar erro se estiver ausente.
# union()                - Une conjuntos.
# intersection()         - Retorna elementos em comum.
# difference()           - Retorna elementos exclusivos do primeiro conjunto.
# symmetric_difference() - Retorna elementos não compartilhados.


numeros = {10, 20, 20, 30, 30, 40}

print(numeros)


numeros.add(50)
print(numeros)


numeros.update([60, 70])
print(numeros)


numeros.remove(20)
print(numeros)


numeros.discard(100)
print(numeros)


conjunto_a = {1, 2, 3, 4}
conjunto_b = {3, 4, 5, 6}

print(conjunto_a.union(conjunto_b))
print(conjunto_a.intersection(conjunto_b))
print(conjunto_a.difference(conjunto_b))
print(conjunto_a.symmetric_difference(conjunto_b))


print(conjunto_a | conjunto_b)
print(conjunto_a & conjunto_b)
print(conjunto_a - conjunto_b)
print(conjunto_a ^ conjunto_b)


clientes = ["Ana", "Julia", "Ana", "Mariana", "Julia"]

clientes_unicos = set(clientes)

print(clientes_unicos)
print(f"Total de clientes únicos: {len(clientes_unicos)}")