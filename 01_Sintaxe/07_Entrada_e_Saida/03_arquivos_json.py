# JSON é um formato utilizado para armazenar e compartilhar dados.
# Sua estrutura é parecida com os dicionários e listas do Python.

# json.dump() - Salva dados em um arquivo JSON.
# json.load() - Lê dados de um arquivo JSON.
# json.dumps() - Converte dados Python para uma string JSON.
# json.loads() - Converte uma string JSON para dados Python.
# indent - Organiza a formatação do arquivo.
# ensure_ascii=False - Preserva os caracteres acentuados.


import json


pessoa = {
    "nome": "Ariane",
    "idade": 23,
    "cidade": "São Paulo"
}


with open("cadastro.json", "w", encoding="utf-8") as arquivo:
    json.dump(pessoa, arquivo, indent=4, ensure_ascii=False)


with open("cadastro.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

print(dados)
print(dados["nome"])
print(dados["idade"])


dados["idade"] = 24
dados["ativo"] = True


with open("cadastro.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, indent=4, ensure_ascii=False)


clientes = [
    {"nome": "Ana", "idade": 23, "salario": 2500},
    {"nome": "Julia", "idade": 25, "salario": 3200},
    {"nome": "Mariana", "idade": 30, "salario": 4500}
]


with open("clientes.json", "w", encoding="utf-8") as arquivo:
    json.dump(clientes, arquivo, indent=4, ensure_ascii=False)


with open("clientes.json", "r", encoding="utf-8") as arquivo:
    clientes = json.load(arquivo)


salarios = []

for cliente in clientes:
    print(f"Nome: {cliente['nome']}")
    print(f"Salário: R$ {cliente['salario']:.2f}")

    salarios.append(cliente["salario"])


print(f"Total de clientes: {len(clientes)}")
print(f"Média salarial: R$ {sum(salarios) / len(salarios):.2f}")


texto_json = json.dumps(pessoa, ensure_ascii=False)

print(texto_json)

dados_python = json.loads(texto_json)

print(type(dados_python))