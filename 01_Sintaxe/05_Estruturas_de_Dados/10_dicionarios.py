# Dicionários armazenam informações através de chaves e valores.

# get() - Consulta um valor.
# keys() - Retorna as chaves.
# values() - Retorna os valores.
# items() - Retorna as chaves e valores.
# update() - Atualiza informações.
# pop() - Remove uma chave.
# clear() - Limpa o dicionário.


pessoa = {
    "nome": "Ariane",
    "idade": 23,
    "altura": 1.65
}

print(pessoa)
print(pessoa["nome"])
print(pessoa["idade"])


pessoa["idade"] = 24

print(pessoa)


pessoa["peso"] = 65

print(pessoa)


print(pessoa.keys())
print(pessoa.values())
print(pessoa.items())


for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")


print(pessoa.get("nome"))
print(pessoa.get("telefone", "Não informado"))


pessoa.update({"idade": 25})

print(pessoa)


pessoa.pop("peso")

print(pessoa)