# Operadores lógicos permitem combinar condições.

# and - E.
# or - OU.
# not - Negação.
# in - Verifica se existe.
# not in - Verifica se não existe.


idade = 23
ativo = True

print(idade >= 18 and ativo)
print(idade >= 18 or ativo)
print(not ativo)


nomes = ["Ana", "Julia", "Mariana"]

print("Ana" in nomes)
print("Regina" not in nomes)


numeros = [10, 20, 30, 40, 50]

for numero in numeros:
    if numero >= 20 and numero <= 40:
        print(numero)


nome = input("Digite um nome: ").strip().title()

if nome in nomes:
    print("Nome encontrado")
else:
    print("Nome não encontrado")