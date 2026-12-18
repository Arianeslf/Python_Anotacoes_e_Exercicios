# O return permite retornar um resultado de dentro de uma função.
# O print() apenas exibe o resultado no terminal.
# O return permite armazenar, reutilizar e realizar cálculos com o resultado.


def somar_print(a, b):
    print(a + b)

somar_print(10, 20)


def somar(a, b):
    return a + b

resultado = somar(10, 20)

print(resultado)


def calcular_media(nota_1, nota_2, nota_3):
    return (nota_1 + nota_2 + nota_3) / 3

media = calcular_media(8, 7, 9)

print(f"Média: {media:.2f}")


def calcular_desconto(valor, porcentagem):
    return valor * (porcentagem / 100)

valor_produto = 500
desconto = calcular_desconto(valor_produto, 15)
valor_final = valor_produto - desconto

print(f"Valor original: R$ {valor_produto:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")