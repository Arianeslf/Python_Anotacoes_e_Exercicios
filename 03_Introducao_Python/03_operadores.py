variavel_x = 12
variavel_y = 11

soma = variavel_x + variavel_y

print(soma)

print(f"a soma dessas duas variaveis é {variavel_y + variavel_x}")
print(f"a diferença dessas duas variaveis é {abs(variavel_y - variavel_x)}")
print(f"a divisão dessas duas variaveis é {variavel_y / variavel_x}")
print(f"a divisão inteira dessas duas variaveis é {variavel_y // variavel_x}")
print(f"a multiplicação dessas duas variaveis é {variavel_y * variavel_x}")
print(f"O resto dessas duas variaveis é {variavel_y % variavel_x}")
print(f"a potenciação dessas duas variaveis é {variavel_y ** variavel_x}")

nota_f = float(input("Digite a sua primeira nota: "))
nota_s = float(input("Digite a sua segunda nota: "))
nota_t = float(input("Digite a sua terceira nota: "))
soma_m = nota_f + nota_s + nota_t 

print(f"A media da 3 notas é {soma_m / 3:.2f}")


# Desconto de 15%

valor_carro = float(input("Digite o valor do carro: "))
porcentagem = valor_carro * ( 15 /100)

print(f"O valor do carro era {valor_carro} e com os 15% ficou {valor_carro - porcentagem}")



