# *args e **kwargs permitem que uma função receba uma quantidade variável de argumentos.
# *args recebe argumentos posicionais e os armazena em uma tupla (tuple).
# **kwargs recebe argumentos nomeados e os armazena em um dicionário (dict).


def somar(*args):
    return sum(args)


print(somar(10, 20))
print(somar(10, 20, 30))
print(somar(10, 20, 30, 40, 50))


def exibir_nomes(*args):
    for nome in args:
        print(nome)


exibir_nomes("Ariane", "Mariana", "Julia")


def calcular_media(*args):
    return sum(args) / len(args) if args else 0


media = calcular_media(8, 7, 9, 10)

print(f"Média: {media:.2f}")


def cadastro(**kwargs):
    for chave, valor in kwargs.items():
        print(f"{chave}: {valor}")


cadastro(nome="Ariane", idade=23, altura=1.65)


def verificar_tipos(*args, **kwargs):
    print(f"ARGS: {args}")
    print(f"TIPO: {type(args).__name__}")

    print(f"KWARGS: {kwargs}")
    print(f"TIPO: {type(kwargs).__name__}")


verificar_tipos(10, 20, 30, nome="Julia", idade=25)


def analisar_vendas(*args, **kwargs):
    print(f"Empresa: {kwargs.get('empresa')}")
    print(f"Período: {kwargs.get('periodo')}")
    print(f"Total de vendas: R$ {sum(args):.2f}")
    print(f"Média de vendas: R$ {sum(args) / len(args):.2f}" if args else "Nenhuma venda registrada")


analisar_vendas(
    1500, 2300, 1800, 3500,
    empresa="Mercado Central",
    periodo="Dezembro"
)