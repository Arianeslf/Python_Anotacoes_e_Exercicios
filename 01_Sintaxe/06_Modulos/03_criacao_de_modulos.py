# Podemos criar nossos próprios módulos para reutilizar códigos e funções.
# O import permite acessar funções de outros arquivos Python.
# __name__ informa o nome do módulo.
# __main__ indica que o arquivo está sendo executado diretamente.


import calculos


print(calculos.somar(10, 20))
print(calculos.subtrair(50, 20))
print(calculos.multiplicar(5, 4))


numeros = [10, 20, 30, 40, 50]

resultado = calculos.calcular_media(numeros)

print(f"A média é {resultado:.2f}")


valor = 1500
desconto = calculos.calcular_desconto(valor, 10)

print(f"Valor original: R$ {valor:.2f}")
print(f"Valor com desconto: R$ {valor - desconto:.2f}")


if __name__ == "__main__":
    print("O arquivo foi executado diretamente")