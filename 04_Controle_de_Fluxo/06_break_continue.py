# Esses comandos permitem controlar o comportamento dos laços de repetição for e while.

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


# Criar um programa que solicita uma senha repetidamente até o usuário acertar, utilizando while True e break.


senha = 17232

cadastro_senha = int(input("Digite a senha: "))

while True:
    if cadastro_senha == senha:
        print("Sucesso!!")
        break
    else:
        print("Erro: Senha incorreta!!")
        cadastro_senha = int(input("Digite a senha: "))


        
