# CSV é um formato utilizado para armazenar dados em linhas e colunas.
# É muito utilizado em planilhas, bancos de dados e análise de dados.

# csv.reader() - Lê as linhas de um CSV.
# csv.writer() - Escreve informações em um CSV.
# writerow() - Escreve uma linha.
# writerows() - Escreve várias linhas.
# csv.DictReader() - Lê cada registro como um dicionário.
# delimiter - Define o separador das colunas.


import csv


produtos = [
    ["Produto", "Preco", "Quantidade"],
    ["Arroz", 25.50, 10],
    ["Feijão", 8.50, 20],
    ["Macarrão", 6.00, 15],
    ["Leite", 5.50, 30]
]


with open("produtos.csv", "w", encoding="utf-8", newline="") as arquivo:
    escritor = csv.writer(arquivo, delimiter=";")

    escritor.writerows(produtos)


with open("produtos.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo, delimiter=";")

    for linha in leitor:
        print(linha)


with open("produtos.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")

    total = 0
    quantidade_total = 0

    for produto in leitor:
        nome = produto["Produto"]
        preco = float(produto["Preco"])
        quantidade = int(produto["Quantidade"])

        valor_estoque = preco * quantidade

        total += valor_estoque
        quantidade_total += quantidade

        print(f"{nome}: R$ {valor_estoque:.2f}")


print(f"Valor total em estoque: R$ {total:.2f}")
print(f"Quantidade de produtos: {quantidade_total}")


with open("produtos.csv", "a", encoding="utf-8", newline="") as arquivo:
    escritor = csv.writer(arquivo, delimiter=";")

    escritor.writerow(["Açúcar", 4.50, 25])


print("Produto adicionado com sucesso!")