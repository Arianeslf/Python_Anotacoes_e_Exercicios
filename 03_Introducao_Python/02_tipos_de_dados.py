pessoa = "Ariane"

print(f"NOME: {pessoa} | TIPO: {type(pessoa).__name__}")

idade = 34

print(f"IDADE: {idade} | TIPO: {type(idade).__name__}")


altura = 1.45

print(f"ALTURA: {altura} | TIPO: {type(altura).__name__}")


idade_bool = int(input("Qual é sua idade? ").strip().lower())
if idade_bool >= 18:
    print("Maior de Idade")
else:
    print("Menor de idade")

carro_marca = None

print(f"CARRO: {carro_marca} | TIPO: {type(carro_marca).__name__}")


carro_marca = "Honda"

if carro_marca is None:
    print("Nenhuma marca informada")
else: 
    print(carro_marca)


    # DADOS

cliente = {
    "nome" : "Regina",
    "idade" : 23,
    "peso" : None,
    "hobby" : None,
}

for chave, valor in cliente.items():
    if valor is None:
        print(f"{chave}: Informação ausente")
    else:
        print(f"{chave}: {valor}")