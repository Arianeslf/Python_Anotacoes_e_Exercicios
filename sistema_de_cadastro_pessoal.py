print("=" * 40)
print("SISTEMA DE CADASTRO" .center(40))
print("=" * 40)


nome = input("Qual é seu nome? ")

if nome == "" :
    print("Erro: o nome não pode estar vazio.")
else:
    print("Seja Bem-Vindo " + nome.strip())