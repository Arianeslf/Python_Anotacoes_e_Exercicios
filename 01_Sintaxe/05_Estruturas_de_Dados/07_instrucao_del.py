# A instrução del permite excluir variáveis, elementos e partes de uma lista.
# Diferentemente do pop(), não retorna o elemento removido.


numeros = [10, 20, 30, 40, 50]

del numeros[0]

print(numeros)


del numeros[-1]

print(numeros)


nomes = ["Ariane", "Julia", "Mariana", "Regina"]

del nomes[1:3]

print(nomes)


cliente = {
    "nome": "Ariane",
    "idade": 23,
    "telefone": "11999999999"
}

del cliente["telefone"]

print(cliente)


numeros = [10, 20, 30]

del numeros[:]

print(numeros)