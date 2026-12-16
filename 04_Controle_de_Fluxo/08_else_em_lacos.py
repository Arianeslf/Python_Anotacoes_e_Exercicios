# Além de utilizar else com if, o Python permite utilizá-lo com for e while.

# # O else é executado quando o laço termina normalmente, sem ser interrompido por um break


for numero in range(1, 6):
    print(numero)
else:
    print("Contagem finalizada!")

for numero in range(1, 6):
    if numero == 3:
        break

    print(numero)
else:
    print("Contagem finalizada!")


contador = 1
while contador <= 5:
    print(contador)
    contador += 1
else:
    print("Repetição concluída!")


# Validação de senha

senha_correta = 1234

tentativas = 3



while tentativas > 0:
    digite = int(input("Digite a senha: "))

    if digite == senha_correta:
        print("Acesso permitido!")
        break

    tentativas -= 1
    print(f"Senha incorreta! Restam {tentativas} tentativas.")
else:
    print("Acesso bloqueado!")

