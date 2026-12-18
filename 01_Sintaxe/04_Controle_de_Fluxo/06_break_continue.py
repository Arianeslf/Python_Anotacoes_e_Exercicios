# Os comandos break e continue permitem controlar o comportamento dos laços for e while.
# break: interrompe completamente o laço de repetição.
# continue: pula a iteração atual e segue para a próxima.


for numero in range(0, 11):
    if numero == 5:
        break
    print(numero)


for numero in range(0, 11):
    if numero == 5:
        continue
    print(numero)


for numero in range(0, 21):
    if numero == 12:
        continue
    print(numero)


for numero in range(0, 21):
    if numero == 7:
        continue
    print(numero)


for numero in range(0, 21):
    if numero % 2 != 0:
        continue
    print(numero)


senha = "17232"

while True:
    cadastro_senha = input("Digite a senha: ").strip()

    if cadastro_senha == senha:
        print("Sucesso! Acesso permitido.")
        break
    else:
        print("Erro: senha incorreta!")