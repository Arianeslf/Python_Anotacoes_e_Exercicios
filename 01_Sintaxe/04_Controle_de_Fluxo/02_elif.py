# O elif (else if) permite verificar outras condições quando as anteriores são falsas.
# As condições são verificadas em ordem, e apenas o primeiro bloco verdadeiro é executado.


idade = int(input("Digite sua idade: "))

if idade < 12:
    print("Criança")
elif idade < 18:
    print("Adolescente")
elif idade < 60:
    print("Adulto")
else:
    print("Idoso")


nota = float(input("Digite sua nota: "))

if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")


numero = int(input("Digite um número: "))

if numero > 0:
    print("Número positivo")
elif numero < 0:
    print("Número negativo")
else:
    print("Número igual a zero")


estoque = 15

if estoque == 0:
    print("Produto indisponível")
elif estoque <= 10:
    print("Estoque baixo")
elif estoque <= 30:
    print("Estoque moderado")
else:
    print("Estoque alto")


vendas = 850
meta = 1000

percentual = vendas / meta

print(f"Percentual da meta atingida: {percentual:.2%}")

if percentual >= 1:
    print("Meta atingida")
elif percentual >= 0.75:
    print("Bom desempenho")
elif percentual >= 0.50:
    print("Desempenho moderado")
else:
    print("Desempenho baixo")