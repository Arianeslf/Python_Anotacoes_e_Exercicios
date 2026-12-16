
# O return permite retornar um resultado de dentro de uma função para que ele possa ser armazenado, reutilizado ou utilizado em outros cálculos.

def somar(a, b):
    print(a + b)

somar(10, 20)

def somar(a, b):
    return a + b

resultado = somar(10, 20)

print(resultado)

