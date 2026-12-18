# O import permite importar módulos do Python.
# O from permite importar apenas uma função específica.
# O as permite utilizar um apelido para um módulo ou função.


import math
import random
from math import sqrt
from random import randint
from statistics import mean as media
import math as m


print(math.sqrt(25))
print(math.pi)


numero = random.randint(1, 10)

print(numero)


print(sqrt(64))
print(randint(1, 50))


print(m.pow(2, 3))
print(m.sqrt(100))


notas = [7, 8, 9, 10]

print(f"A média das notas é {media(notas):.2f}")