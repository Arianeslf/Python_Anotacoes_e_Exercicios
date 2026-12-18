# O range() gera uma sequência de números inteiros, sendo muito utilizado em conjunto com o for.

# Sintaxe: range(inicio, fim, passo)

# Parâmetro    Função
# inicio       Número inicial, incluso na sequência.
# fim          Número final, não incluso na sequência.
# passo        Intervalo entre os números.

# Regras para utilizar um acumulador:
# Antes do for: inicialize o acumulador (soma = 0).
# Dentro do for: acumule os valores (soma += numero).
# Depois do for: exiba o resultado final (print(soma)).


for numero in range(5):
    print(numero)


for numero in range(1, 12):
    print(numero)


for numero in range(4, 13, 4):
    print(numero)


for numero in range(10, 0, -1):
    print(numero)


soma = 0

for numero in range(1, 101):
    soma += numero

print(f"Soma total: {soma}")


tabuada = int(input("Digite o número da tabuada de multiplicação: "))

for numero in range(0, 11):
    multiplicacao = tabuada * numero
    print(f"{tabuada} x {numero} = {multiplicacao}")