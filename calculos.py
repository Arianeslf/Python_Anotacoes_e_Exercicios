# Módulo que criei para praticar a importação e reutilização de funções.


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def calcular_media(numeros):
    return sum(numeros) / len(numeros)


def calcular_desconto(valor, porcentagem):
    return valor * (porcentagem / 100)


if __name__ == "__main__":
    print(somar(10, 20))