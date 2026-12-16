# 1. Indexação (Indexing)
# # A indexação permite acessar um caractere específico de uma string através da sua posição. Em Python, a contagem começa em 0.


animal = "Cachorro"

print(animal[0]) #c
print(animal[1]) #a
print(animal[2]) #c
print(animal[3]) #h
print(animal[4]) #o
print(animal[5]) #r
print(animal[6]) #r
print(animal[7]) #o

# Os índices negativos permitem acessar os caracteres de trás para frente.

palavra = "Python"

print(palavra[0])   # P
print(palavra[1])   # y
print(palavra[2])   # t
print(palavra[-1])  # n
print(palavra[-2])  # o


# 2. Fatiamento (Slicing)
# O fatiamento permite extrair uma parte da string.

# sintaxe
# variavel[inicio:fim:passo]

palavra = "Python"

print(palavra[0:3])  # Pyt
print(palavra[2:5])  # tho
print(palavra[:3])   # Pyt
print(palavra[3:])   # hon
print(palavra[::2])  # Pto
print(palavra[::-1]) # nohtyP



frase = "Aprendendo Python"

print(frase[0:1])
print(frase[-1])
print(frase[0:6])
print(frase[14::])