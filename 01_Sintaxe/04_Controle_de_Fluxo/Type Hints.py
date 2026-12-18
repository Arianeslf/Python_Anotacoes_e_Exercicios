# Type Hints são anotações que indicam os tipos esperados de variáveis,
# parâmetros e retornos de funções.
# Não impedem automaticamente a utilização de tipos incorretos.


nome: str = "Ariane"
idade: int = 23
altura: float = 1.65
ativo: bool = True

print(nome, idade, altura, ativo)


def somar(a: int, b: int) -> int:
    return a + b

print(somar(10, 20))


def apresentar(nome: str, idade: int) -> str:
    return f"{nome} possui {idade} anos."

print(apresentar("Mariana", 25))


def verificar_idade(idade: int) -> bool:
    return idade >= 18

print(verificar_idade(23))


def exibir_mensagem(mensagem: str) -> None:
    print(mensagem)

exibir_mensagem("Cadastro realizado com sucesso!")


def calcular_media(numeros: list[float]) -> float:
    return sum(numeros) / len(numeros)

notas = [8.5, 7.0, 9.5]

print(f"Média: {calcular_media(notas):.2f}")