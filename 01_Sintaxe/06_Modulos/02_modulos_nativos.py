# Módulos nativos fazem parte da biblioteca padrão do Python.
# math - Realiza operações matemáticas.
# random - Gera valores aleatórios.
# statistics - Realiza cálculos estatísticos.
# datetime - Trabalha com datas e horários.

# sqrt() - Raiz quadrada.
# ceil() - Arredonda para cima.
# floor() - Arredonda para baixo.
# randint() - Gera um número inteiro aleatório.
# choice() - Escolhe um elemento aleatório.
# mean() - Média.
# median() - Mediana.
# mode() - Moda.
# stdev() - Desvio padrão amostral.


import math
import random
import statistics
from datetime import datetime


numero = 25

print(math.sqrt(numero))
print(math.ceil(12.5))
print(math.floor(12.5))


numero = random.randint(1, 100)

print(f"Número sorteado: {numero}")


nomes = ["Ana", "Julia", "Mariana", "Ariane"]

print(random.choice(nomes))


notas = [7, 8, 5, 10, 8, 9]

print(f"Média: {statistics.mean(notas):.2f}")
print(f"Mediana: {statistics.median(notas)}")
print(f"Moda: {statistics.mode(notas)}")
print(f"Desvio padrão: {statistics.stdev(notas):.2f}")


vendas = [1500, 2300, 1200, 3500, 2800]

print(f"Total de vendas: R$ {sum(vendas):.2f}")
print(f"Média de vendas: R$ {statistics.mean(vendas):.2f}")
print(f"Maior venda: R$ {max(vendas):.2f}")
print(f"Menor venda: R$ {min(vendas):.2f}")


data = datetime.now()

print(data)
print(data.strftime("%d/%m/%Y"))
print(data.strftime("%H:%M:%S"))