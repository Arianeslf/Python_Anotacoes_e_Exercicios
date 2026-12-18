# Os erros podem acontecer durante a escrita ou execução de um código.

# SyntaxError - Erro na sintaxe do código.
# IndentationError - Erro de indentação.
# ValueError - Valor inválido.
# TypeError - Tipo de dado incompatível.
# NameError - Variável não definida.
# IndexError - Índice inexistente.
# KeyError - Chave inexistente em um dicionário.
# ZeroDivisionError - Divisão por zero.
# FileNotFoundError - Arquivo não encontrado.
# AttributeError - Método ou atributo inexistente.


try:
    numero = int("Python")

except ValueError:
    print("Erro ao converter o valor")


try:
    resultado = 10 / 0

except ZeroDivisionError:
    print("Não é possível dividir por zero")


numeros = [10, 20, 30]

try:
    print(numeros[5])

except IndexError:
    print("Essa posição não existe na lista")


pessoa = {
    "nome": "Ariane",
    "idade": 23
}

try:
    print(pessoa["altura"])

except KeyError:
    print("Essa informação não existe no cadastro")


try:
    with open("arquivo_inexistente.txt", "r") as arquivo:
        print(arquivo.read())

except FileNotFoundError:
    print("Arquivo não encontrado")