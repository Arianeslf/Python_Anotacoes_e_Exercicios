# O input() permite receber informações do usuário.
# O print() permite exibir informações no terminal.

# f-string - Permite colocar variáveis dentro de um texto.
# format() - Outra forma de formatar textos.
# str() - Converte um valor para string.
# repr() - Mostra uma representação mais detalhada do valor.

# :.2f - Duas casas decimais.
# :.2% - Formatação de porcentagem.
# :^30 - Centraliza um texto.
# :<30 - Alinha à esquerda.
# :>30 - Alinha à direita.


nome = input("Digite seu nome: ").strip().title()
idade = int(input("Digite sua idade: "))

print(f"Nome: {nome} | Idade: {idade}")


valor = 1250.567

print(f"Valor: R$ {valor:.2f}")


total = 200
aprovados = 150

porcentagem = aprovados / total

print(f"Porcentagem de aprovação: {porcentagem:.2%}")


print("=" * 30)
print(f"{'RELATORIO':^30}")
print("=" * 30)


produto = "Notebook"
preco = 2500

print("Produto: {} | Preço: {:.2f}".format(produto, preco))


texto = "Python\nDados"

print(str(texto))
print(repr(texto))


produtos = ["Arroz", "Feijão", "Macarrão"]
precos = [25.50, 8.50, 6.00]

print(f"{'PRODUTO':<20}{'PREÇO':>10}")

for produto, preco in zip(produtos, precos):
    print(f"{produto:<20}{preco:>10.2f}")