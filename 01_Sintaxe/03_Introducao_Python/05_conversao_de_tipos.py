# A conversão de tipos, também chamada de casting, permite transformar um tipo de dado em outro.

# Função    Converte para    Exemplo          Resultado
# int()     Inteiro          int("23")        23
# float()   Decimal          float("1.65")    1.65
# str()     Texto            str(23)          "23"
# bool()    Booleano         bool(1)          True


idade = "23"

print(f"Valor: {idade} | Tipo: {type(idade).__name__}")

idade = int(idade)

print(f"Valor: {idade} | Tipo: {type(idade).__name__}")


print(int(10.9))
print(int("23"))


print(float(10))
print(float("1.65"))


print(str(23))
print(str(1.65))


print(bool(0))
print(bool(1))
print(bool(""))
print(bool("Python"))
print(bool("False"))