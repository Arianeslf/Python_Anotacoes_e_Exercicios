# O pass é uma instrução que não realiza nenhuma ação. É utilizado quando precisamos deixar um bloco de código vazio temporariamente, sem gerar um erro de sintaxe.


idade = 23

if idade >= 18:
    pass
else:
    print("Menor de idade")

for numero in range(1, 6):
    if numero == 3:
        pass

    print(numero)


#     Comando	Comportamento
# break	Encerra o laço.
# continue	Pula a repetição atual.
# # pass	Não realiza nenhuma ação.


