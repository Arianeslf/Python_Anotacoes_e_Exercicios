local = input("Digite o nome do local: ").strip().title()

coordenada_x = float(input("Digite a coordenada X: "))
coordenada_y = float(input("Digite a coordenada Y: "))

registro = (local, coordenada_x, coordenada_y)

print(registro)


print("=" * 30)
print("LOCAL CADASTRADO".center(30))
print("=" * 30)

print(f"Local: {registro[0]}")
print(f"Coordenada X: {registro[1]}")
print(f"Coordenada Y: {registro[2]}")


nome, x, y = registro

print(f"{nome} possui as coordenadas {x} e {y}")