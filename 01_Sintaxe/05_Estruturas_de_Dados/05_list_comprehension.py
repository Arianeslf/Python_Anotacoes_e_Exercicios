# List comprehension permite criar listas de maneira compacta.
# Pode ser utilizada para transformar e filtrar dados.

# Sintaxe: [expressao for elemento in iteravel]
# Com condição: [expressao for elemento in iteravel if condicao]


numeros = [1, 2, 3, 4, 5]

dobros = []

for numero in numeros:
    dobros.append(numero * 2)

print(dobros)


dobros = [numero * 2 for numero in numeros]

print(dobros)


quadrados = [numero ** 2 for numero in numeros]

print(quadrados)


pares = [numero for numero in range(1, 21) if numero % 2 == 0]

print(pares)


nomes = ["  ariane ", "JULIA", " mariana  "]

nomes_limpos = [nome.strip().title() for nome in nomes]

print(nomes_limpos)


vendas = [100, 500, 1500, 2300, 800]

vendas_filtradas = [venda for venda in vendas if venda >= 1000]

print(vendas_filtradas)