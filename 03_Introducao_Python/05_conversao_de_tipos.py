    # A conversão de tipos, também chamada de casting, permite transformar um tipo de dado em outro.
   

# Função	Converte para	            Exemplo	Resultado
# int() 	Inteiro	"int(""23"")"	         23
# float()	Decimal	"float(""1.65"")"	    1.65
# str() 	Texto str(23)	               """23"""
# bool()	Booleano bool(1)                True

idade = "23"

print(type(idade))

idade = int(idade)

print(type(idade))

print(int(10.9))       # 10
print(float(10))       # 10.0
print(bool(0))         # False
print(bool(1))         # True
print(bool(""))        # False
print(bool("Python"))  # True
print(bool("False"))   # True