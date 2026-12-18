# Listas são estruturas de dados que armazenam vários valores.
# São ordenadas, mutáveis e permitem elementos duplicados.
# São representadas por colchetes [].


nomes = ["Ariane", "Julia", "Mariana"]

print(nomes)
print(nomes[0])
print(nomes[-1])
print(len(nomes))


nomes[1] = "Regina"

print(nomes)


numeros = [10, 20, 30, 40, 50]

print(numeros[0:3])
print(numeros[::-1])


for numero in numeros:
    print(numero)


vendas = [1500, 2300, 1800, 3500]

print(f"Total: R$ {sum(vendas):.2f}")
print(f"Média: R$ {sum(vendas) / len(vendas):.2f}")
print(f"Maior venda: R$ {max(vendas):.2f}")
print(f"Menor venda: R$ {min(vendas):.2f}")