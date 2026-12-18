# Introdução teórica

# é uma maneira de organizar o codigo no qual é usado muito hj em dia

# - Evitar repetição de código.
# - Organizar melhor as informações.
# - Reutilizar códigos.
# - Facilitar a manutenção dos sistemas.
# - Desenvolver projetos maiores.

# A POO está relacionada à arquitetura de software, pois ajuda
# a estruturar e organizar o desenvolvimento de sistemas.
# A POO é utilizada na arquitetura de software para organizar sistemas,
# aplicando conceitos como MVC (Model-View-Controller), separação
# em camadas e componentização.


# UML
# - uma linguagem de notação
# - Organizar o sistema antes de escrever o código.
# - Visualizar as classes, atributos e métodos.
# - Entender como as classes se relacionam.
# - Facilitar a comunicação entre desenvolvedores.


# 2. Escopo local
# Uma variável criada dentro de uma função normalmente só pode ser acessada dentro daquela função.

def cadastro():
    nome ="Tiago"
    print(nome)

cadastro()

# print(nome)

# Teremos um NameError, porque a variável nome pertence ao escopo local da função isso acontece se tentarmos chama-la fora da função.
# 3. Escopo global
# Uma variável criada fora das funções pode ser acessada dentro delas.

nome = "tiago"


def cadastro():
    print(nome)

cadastro()

print(nome)

# 1. Palavra reservada global
# O global permite modificar uma variável global dentro de uma função.

# Observe o código sem utilizar global:

numero = 10 

def alterar():
    numero = 30 
    print(numero)

alterar()

print(numero)

# Agora utilizando global:

numero = 10 

def alterar():
    global numero
    numero = 20

alterar()

print(numero)


# 2. Palavra reservada nonlocal
# O nonlocal permite modificar uma variável que pertence a uma função externa.

# Para isso, precisamos ter uma função dentro de outra.

def externa():
    numero = 20 
    def interna():
        nonlocal numero
        numero = 30 

    interna()
    print(numero)

externa()


# Palavra	Qual variável modifica?
# global	Variável global do programa (módulo).
# nonlocal	Variável de uma função externa.

# Evitar utilizar global desnecessariamente.
# Geralmente, é melhor trabalhar com parâmetros e return, pois facilita a organização do código.


estoque = 100 

def adicionar_produtos(quantidade):
    global estoque
    estoque += quantidade
    print(f"Agora o estoque está com {estoque}")

adicionar_produtos(20)
adicionar_produtos(30)
adicionar_produtos(10)


# O que é LEGB?
# É a ordem em que o Python procura uma variável quando você utiliza seu nome.

# Local
# Dentro da função atual.

# Enclosing
# Dentro de uma função externa.

# Global
# Fora das funções, no módulo.

# Built-in
# Nomes nativos do Python, como print() e len().


# O Python procura o nome nessa ordem até encontrá-lo.

nome = "global"

def externo():
    nome = "externa"

    def interno():
        nome = "local"
        print(nome)

    interno()

externo()