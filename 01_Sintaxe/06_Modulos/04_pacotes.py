# Pacotes são utilizados para organizar módulos dentro de pastas.
# O __init__.py identifica um pacote regular.
# O dir() mostra os atributos e métodos disponíveis.
# O help() apresenta informações sobre uma função ou método.


from ferramentas.operacoes import dobro, calcular_total
import math


numero = 10

print(dobro(numero))


vendas = [100, 200, 300, 400]

print(f"Total das vendas: {calcular_total(vendas)}")


print(dir(math))


nome = "Mariana"

print(dir(nome))


numeros = [10, 20, 30]

print(dir(numeros))


help(str.replace)
help(list.append)