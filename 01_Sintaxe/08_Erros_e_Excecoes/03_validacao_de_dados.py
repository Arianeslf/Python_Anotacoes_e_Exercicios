# A validação de dados permite identificar informações incorretas.
# O raise permite gerar uma exceção manualmente.
# Também podemos criar nossas próprias exceções utilizando classes.


def verificar_idade(idade):
    if idade < 0 or idade > 120:
        raise ValueError("Idade inválida")

    return idade


try:
    idade = int(input("Digite sua idade: "))

    print(verificar_idade(idade))

except ValueError as erro:
    print(f"Erro: {erro}")


def verificar_preco(preco):
    if preco <= 0:
        raise ValueError("O preço deve ser maior que zero")

    return preco


try:
    preco = float(input("Digite o preço do produto: "))

    print(f"Preço: R$ {verificar_preco(preco):.2f}")

except ValueError as erro:
    print(f"Erro: {erro}")


class EstoqueInvalidoError(Exception):
    pass


def verificar_estoque(quantidade):
    if quantidade < 0:
        raise EstoqueInvalidoError("O estoque não pode ser negativo")

    return quantidade


try:
    quantidade = int(input("Digite a quantidade em estoque: "))

    print(verificar_estoque(quantidade))

except EstoqueInvalidoError as erro:
    print(erro)

except ValueError:
    print("Digite um número inteiro")


precos = ["150,50", "200", "erro", "-50", "", "350,90"]

precos_validos = []
precos_invalidos = []

for preco in precos:
    try:
        valor = float(preco.replace(",", "."))

        verificar_preco(valor)

        precos_validos.append(valor)

    except ValueError:
        precos_invalidos.append(preco)


print("=" * 40)
print("RELATÓRIO DE VALIDAÇÃO".center(40))
print("=" * 40)

print(f"Dados recebidos: {len(precos)}")
print(f"Preços válidos: {precos_validos}")
print(f"Preços inválidos: {precos_invalidos}")

print(f"Total dos preços: R$ {sum(precos_validos):.2f}")

if precos_validos:
    media = sum(precos_validos) / len(precos_validos)

    print(f"Média dos preços: R$ {media:.2f}")

print(f"Taxa de dados válidos: {len(precos_validos) / len(precos):.2%}")