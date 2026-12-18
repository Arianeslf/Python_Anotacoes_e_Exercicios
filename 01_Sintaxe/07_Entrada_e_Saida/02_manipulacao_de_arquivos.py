# O open() permite abrir e manipular arquivos.
# O with fecha o arquivo automaticamente após sua utilização.

# Modos de abertura:
# r - Leitura.
# w - Escrita, substituindo o conteúdo anterior.
# a - Adiciona informações ao final do arquivo.
# x - Cria um arquivo novo.

# read() - Lê todo o conteúdo.
# readline() - Lê uma linha.
# readlines() - Retorna as linhas em uma lista.
# write() - Escreve informações no arquivo.
# encoding="utf-8" - Permite trabalhar com acentos e outros caracteres.


with open("anotacoes.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Estudando Python\n")
    arquivo.write("Manipulação de arquivos\n")


with open("anotacoes.txt", "r", encoding="utf-8") as arquivo:
    texto = arquivo.read()

    print(texto)


with open("anotacoes.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Estudando análise de dados\n")


with open("anotacoes.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

    print(linhas)
    print(f"Quantidade de linhas: {len(linhas)}")


with open("anotacoes.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())


vendas = [1500, 2000, 3500, 800]

total = sum(vendas)
media = total / len(vendas)


with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("RELATORIO DE VENDAS\n\n")
    arquivo.write(f"Total: R$ {total:.2f}\n")
    arquivo.write(f"Média: R$ {media:.2f}\n")
    arquivo.write(f"Maior venda: R$ {max(vendas):.2f}\n")
    arquivo.write(f"Menor venda: R$ {min(vendas):.2f}\n")


print("Relatório criado com sucesso!")