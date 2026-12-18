# O tratamento de exceções permite lidar com erros durante a execução.

# try - Tenta executar um bloco de código.
# except - Trata o erro encontrado.
# else - Executa quando não ocorre nenhum erro no try.
# finally - Executa independentemente de ocorrer um erro.


try:
    idade = int(input("Digite sua idade: "))
    print(f"Sua idade é {idade}")

except ValueError:
    print("Digite apenas números inteiros")


try:
    numero_x = float(input("Digite o primeiro número: "))
    numero_y = float(input("Digite o segundo número: "))

    resultado = numero_x / numero_y

except ValueError:
    print("Digite um número válido")

except ZeroDivisionError:
    print("Não é possível dividir por zero")

else:
    print(f"Resultado: {resultado:.2f}")

finally:
    print("Operação finalizada")


while True:
    try:
        idade = int(input("Digite sua idade: "))

        if idade < 0 or idade > 120:
            print("Idade inválida")
        else:
            break

    except ValueError:
        print("Digite um número inteiro")


print(f"Idade cadastrada: {idade}")


dados = ["10", "20", "Python", "30", "", "50"]

numeros_validos = []
numeros_invalidos = []

for dado in dados:
    try:
        numero = int(dado)
        numeros_validos.append(numero)

    except ValueError:
        numeros_invalidos.append(dado)


print(f"Dados válidos: {numeros_validos}")
print(f"Dados inválidos: {numeros_invalidos}")
print(f"Quantidade de dados válidos: {len(numeros_validos)}")
print(f"Quantidade de dados inválidos: {len(numeros_invalidos)}")

print(f"Porcentagem válida: {len(numeros_validos) / len(dados):.2%}")