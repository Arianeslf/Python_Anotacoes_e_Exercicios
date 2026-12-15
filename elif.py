# nota = int(input("Digite sua nota: "))

# if nota >= 7:
#     print("APROVADO!")
# elif nota >= 5 :
#     print("RECUPERAÇÃO!")
# else:
#     print("REPROVADO!")
print("=" * 40)
print("COMPARAÇÃO DE IDADES".center(40))
print("=" * 40)

print("CADASTRO DE DUAS PESSOAS".center(40))

print("\n1ª Pessoa")
pessoa_a = input("Digite o nome da primeira pessoa: ").strip().title()
idade_a = int(input("Digite a idade da primeira pessoa: "))

print("\n2ª Pessoa")
pessoa_b = input("Digite o nome da segunda pessoa: ").strip().title()
idade_b = int(input("Digite a idade da segunda pessoa: "))

diferenca = abs(idade_a - idade_b)

print("\n" + "=" * 40)
print("RESULTADO".center(40))
print("=" * 40)

if idade_a > idade_b:
    print(f"{pessoa_a} é mais velha que {pessoa_b}.")

elif idade_b > idade_a:
    print(f"{pessoa_b} é mais velha que {pessoa_a}.")

else:
    print("As duas pessoas possuem a mesma idade.")

print(f"A diferença entre as idades é de {diferenca} anos.")