# Filas são estruturas de dados que seguem o princípio FIFO.
# FIFO: First In, First Out.
# O primeiro elemento inserido é o primeiro a ser removido.
# O deque permite adicionar e remover elementos das extremidades.


from collections import deque


fila = deque()

fila.append("Ariane")
fila.append("Julia")
fila.append("Mariana")

print(fila)


atendido = fila.popleft()

print(f"Pessoa atendida: {atendido}")
print(fila)


while fila:
    pessoa = fila.popleft()
    print(f"Atendendo: {pessoa}")

print("Todos os atendimentos foram realizados.")