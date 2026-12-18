# Pilhas são estruturas de dados que seguem o princípio LIFO.
# LIFO: Last In, First Out.
# O último elemento inserido é o primeiro a ser removido.
# Podemos utilizar append() para adicionar e pop() para remover.


pilha = []

pilha.append("Primeiro documento")
pilha.append("Segundo documento")
pilha.append("Terceiro documento")

print(pilha)


removido = pilha.pop()

print(f"Documento removido: {removido}")
print(pilha)


historico = ["Página inicial", "Produtos", "Cadastro"]

print(f"Página atual: {historico[-1]}")

historico.pop()

print(f"Página anterior: {historico[-1]}")