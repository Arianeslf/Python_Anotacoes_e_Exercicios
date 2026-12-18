# Listas aninhadas são listas que armazenam outras listas.
# Podem representar tabelas, matrizes e conjuntos de registros.


matriz = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print(matriz)

print(matriz[0])
print(matriz[0][1])
print(matriz[2][2])


for linha in matriz:
    print(linha)


for linha in matriz:
    for numero in linha:
        print(numero)


alunos = [
    ["Ariane", 8.5, 9.0],
    ["Julia", 7.0, 8.0],
    ["Mariana", 9.5, 10.0]
]

for aluno in alunos:
    nome = aluno[0]
    media = (aluno[1] + aluno[2]) / 2

    print(f"Nome: {nome} | Média: {media:.2f}")


numeros = [numero for linha in matriz for numero in linha]

print(numeros)