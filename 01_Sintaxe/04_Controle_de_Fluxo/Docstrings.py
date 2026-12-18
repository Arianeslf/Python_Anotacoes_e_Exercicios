# Docstrings são utilizadas para documentar funções, explicando sua finalidade,
# seus parâmetros e o resultado retornado.
# São escritas entre três aspas duplas.


def somar(a, b):
    """Retorna a soma de dois números."""
    return a + b

print(somar(10, 20))


def calcular_media(nota_1, nota_2, nota_3):
    """Calcula e retorna a média de três notas."""
    return (nota_1 + nota_2 + nota_3) / 3

print(calcular_media(8, 9, 7))


def calcular_desconto(valor, porcentagem):
    """
    Calcula o valor de um desconto.

    Parâmetros:
        valor: preço original do produto.
        porcentagem: percentual de desconto.

    Retorno:
        Valor do desconto.
    """
    return valor * (porcentagem / 100)

print(calcular_desconto(500, 15))


print(somar.__doc__)

help(calcular_desconto)