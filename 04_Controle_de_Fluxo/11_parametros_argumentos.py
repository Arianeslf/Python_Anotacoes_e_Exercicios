# Até agora, criamos funções que executam tarefas sem receber informações externas. Com parâmetros e argumentos, podemos tornar essas funções mais flexíveis e reutilizáveis.
# 1. Parâmetros
# São as variáveis definidas dentro dos parênteses na criação da função.


def saudacao(nome):
    print(f"Seja bem-vindo, {nome}!")

# 2. Argumentos
# São os valores enviados quando chamamos a função.

saudacao("Ariane")


def somar(a, b):
    print(f"A soma é {a + b}")

somar(10, 20)
somar(50, 30)


def saudaçao(nome):
    print(f"Olá, seja bem-vindo{usuario}")

usuario = input("Qual é o seu nome? ")
saudacao(usuario)
