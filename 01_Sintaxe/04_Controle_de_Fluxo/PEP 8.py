# PEP 8 é um guia de boas práticas para a escrita de códigos Python.

# Principais recomendações:
# Utilizar 4 espaços para indentação.
# Utilizar snake_case em variáveis e funções.
# Utilizar letras maiúsculas em constantes.
# Utilizar PascalCase em classes.
# Utilizar espaços ao redor dos operadores.
# Separar funções com duas linhas em branco.
# Evitar linhas de código com mais de 79 caracteres.
# Utilizar nomes de variáveis claros e descritivos.
# Organizar as importações no início do arquivo.


nome_usuario = "Ariane"
idade_usuario = 23
salario_usuario = 2500.00

IDADE_MINIMA = 18
TAXA_DESCONTO = 0.15


def verificar_idade(idade: int) -> bool:
    return idade >= IDADE_MINIMA


def calcular_desconto(valor: float) -> float:
    return valor * TAXA_DESCONTO


def calcular_media(valores: list[float]) -> float:
    return sum(valores) / len(valores)


print(f"Nome: {nome_usuario}")
print(f"Maior de idade: {verificar_idade(idade_usuario)}")
print(f"Desconto: R$ {calcular_desconto(salario_usuario):.2f}")


vendas = [1500.00, 2300.00, 1800.00]

print(f"Média de vendas: R$ {calcular_media(vendas):.2f}")