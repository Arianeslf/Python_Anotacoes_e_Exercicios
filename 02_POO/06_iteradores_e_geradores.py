# ITERADORES
# Permitem percorrer os elementos de uma coleção,
# um de cada vez.

numeros = [10, 20, 30]

# iter() cria um iterador a partir da lista.
iterador = iter(numeros)

# next() retorna o próximo elemento do iterador.
print(next(iterador))  # 10
print(next(iterador))  # 20
print(next(iterador))  # 30

# O iterador guarda a posição atual.
# Se chamarmos next() novamente, ocorrerá StopIteration.

# Iteradores com tratamentos de erros

nomes = ["Ana", "Maria", "Pedro"]

iterador = iter(nomes)

# Repete até que todos os elementos sejam percorridos.
while True:
    try:
        # Obtém e exibe o próximo elemento.
        nome = next(iterador)
        print(nome)

    except StopIteration:
        # Encerra o while quando não existem mais elementos.
        break


# Geradores

# GERADORES
# Produzem valores conforme são solicitados.

def gerar_numeros():

    # Entrega o valor 10 e pausa a função.
    yield 10

    # Continua daqui na próxima chamada de next().
    yield 20

    # Entrega o último valor.
    yield 30


# Cria o objeto gerador.
gerador = gerar_numeros()

# Cada next() continua a execução da função.
print(next(gerador))  # 10
print(next(gerador))  # 20
print(next(gerador))  # 30


# 4. Geradores utilizando for

def gerar_numeros(limite):

    # Percorre os números de 1 até o limite informado.
    for numero in range(1, limite + 1):

        # Entrega um número por vez.
        yield numero


# Percorre todos os valores produzidos pelo gerador.
for numero in gerar_numeros(5):
    print(numero)