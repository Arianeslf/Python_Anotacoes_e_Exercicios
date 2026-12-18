# Indexação (Indexing) permite acessar caracteres de uma string pela sua posição.
# A contagem dos índices começa em 0.
# Os índices negativos permitem acessar caracteres de trás para frente.
#
# Fatiamento (Slicing) permite extrair partes de uma string.
# Sintaxe: variavel[inicio:fim:passo]
# O índice final não é incluído no resultado.


animal = "Cachorro"

print(animal[0])
print(animal[1])
print(animal[2])
print(animal[3])
print(animal[4])
print(animal[5])
print(animal[6])
print(animal[7])


palavra = "Python"

print(palavra[0])
print(palavra[1])
print(palavra[2])
print(palavra[-1])
print(palavra[-2])


palavra = "Python"

print(palavra[0:3])
print(palavra[2:5])
print(palavra[:3])
print(palavra[3:])
print(palavra[::2])
print(palavra[::-1])


frase = "Aprendendo Python"

print(frase[0:1])
print(frase[-1])
print(frase[0:6])
print(frase[14:])