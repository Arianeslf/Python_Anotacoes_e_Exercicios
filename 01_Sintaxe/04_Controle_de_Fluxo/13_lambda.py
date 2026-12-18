# Lambda é uma função anônima utilizada para realizar operações simples de forma compacta.
# Pode receber vários argumentos, mas possui apenas uma expressão.
# O resultado é retornado automaticamente, sem utilizar return.

# Sintaxe: lambda argumentos: expressão
# lambda parametros: expressao


def somar(a, b):
    return a + b

print(somar(10, 20))


print((lambda a, b: a + b)(10, 20))


print((lambda numero: numero * 2)(10))


print((lambda numero: numero ** 2)(5))


numeros = [1, 2, 3, 4, 5]

dobros = list(map(lambda numero: numero * 2, numeros))

print(dobros)


numeros = [10, 15, 20, 25, 30]

pares = list(filter(lambda numero: numero % 2 == 0, numeros))

print(pares)


produtos = [
    {"nome": "Notebook", "preco": 2500},
    {"nome": "Mouse", "preco": 80},
    {"nome": "Teclado", "preco": 150}
]

produtos_ordenados = sorted(produtos, key=lambda produto: produto["preco"])

for produto in produtos_ordenados:
    print(f"{produto['nome']}: R$ {produto['preco']:.2f}")


divisao = lambda f, g: f / g

print(divisao(10, 2))


print((lambda nome: f"ola seja bem vindo {nome}")("ariane"))

