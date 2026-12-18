# Tipos de dados representam os diferentes valores utilizados em Python: str, int, float, bool e NoneType.

# -------------------- STR --------------------

pessoa = "Ariane"
print(f"NOME: {pessoa} | TIPO: {type(pessoa).__name__}")


# -------------------- INT --------------------

idade = 34
print(f"IDADE: {idade} | TIPO: {type(idade).__name__}")


# -------------------- FLOAT --------------------

altura = 1.45
print(f"ALTURA: {altura} | TIPO: {type(altura).__name__}")


# -------------------- BOOL --------------------

idade = int(input("Qual é sua idade? ").strip())
maior_de_idade = idade >= 18

print(f"MAIOR DE IDADE: {maior_de_idade} | TIPO: {type(maior_de_idade).__name__}")

if maior_de_idade:
    print("Maior de idade")
else:
    print("Menor de idade")


# -------------------- NONE --------------------

carro_marca = None

print(f"CARRO: {carro_marca} | TIPO: {type(carro_marca).__name__}")

carro_marca = "Honda"

if carro_marca is None:
    print("Nenhuma marca informada")
else:
    print(carro_marca)


# -------------------- APLICAÇÃO EM DADOS --------------------

cliente = {
    "nome": "Regina",
    "idade": 23,
    "peso": None,
    "hobby": None
}

for chave, valor in cliente.items():
    if valor is None:
        print(f"{chave}: Informação ausente")
    else:
        print(f"{chave}: {valor}")