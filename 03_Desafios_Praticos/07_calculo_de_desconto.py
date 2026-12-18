
produto = input("Digite o nome do produto: ")
valor = float(input("Digite o valor do produto: "))
porcentagem = float(input("Digite a porcentagem de desconto: "))

desconto = valor * (porcentagem / 100)

valor_final = valor - desconto


print("=" * 30)
print("DESCONTO DO PRODUTO".center(30))
print("=" * 30)

print(f"Produto: {produto}")
print(f"Valor original: R$ {valor:.2f}")
print(f"Desconto: {porcentagem:.0f}%")
print(f"Valor do desconto: R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")