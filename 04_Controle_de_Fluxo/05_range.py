# O range() gera uma sequência de números inteiros, sendo muito utilizado em conjunto com o for.


# sintaxe
# range(inicio, fim, passo)

# Parâmetro	Função
# inicio	    Número inicial, incluso na sequência.
# fim	        Número final, não incluso na sequência.
# passo	    Intervalo entre os números.

for numero in range(5):
    print(numero)

for numero in range(1, 12):
    print(numero)

for numero in range(4, 13, 4):
    print(numero)

for numero in range(10, 0, -1):
    print


soma = 0
for numero in range(1,101):
    soma += numero
print(soma)

# Guarde estas três regras:
# - Antes do for: inicialize o acumulador (soma = 0).
# - Dentro do for: acumule os valores (soma += numero).
# - Depois do for: exiba o resultado final (print(soma)).



tabuada = int(input("numero da tabuada de multiplicação: "))

for numero in range(0, 11):
    multiplicação = tabuada * numero
    print(f"{tabuada} x {numero} = {multiplicação}")

