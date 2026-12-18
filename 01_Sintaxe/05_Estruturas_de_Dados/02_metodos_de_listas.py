# Métodos de listas permitem adicionar, remover, consultar e organizar elementos.

# append()  - Adiciona um elemento ao final.
# extend()  - Adiciona vários elementos.
# insert()  - Insere um elemento em uma posição.
# remove()  - Remove um valor.
# pop()     - Remove e retorna um elemento.
# clear()   - Remove todos os elementos.
# index()   - Retorna a posição de um elemento.
# count()   - Conta ocorrências.
# sort()    - Ordena os elementos.
# reverse() - Inverte a ordem.
# copy()    - Cria uma cópia superficial da lista.


numeros = [10, 30, 20, 40]

numeros.append(50)
print(numeros)


numeros.extend([60, 70])
print(numeros)


numeros.insert(0, 5)
print(numeros)


numeros.remove(30)
print(numeros)


removido = numeros.pop()
print(f"Elemento removido: {removido}")


print(numeros.index(20))
print(numeros.count(10))


numeros.sort()
print(numeros)


numeros.sort(reverse=True)
print(numeros)


numeros.reverse()
print(numeros)


copia = numeros.copy()
print(copia)


numeros.clear()
print(numeros)