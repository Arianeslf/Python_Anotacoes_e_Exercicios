# Strings (str) são utilizadas para armazenar e manipular textos em Python.

# Método         Função
# .upper()       Converte para maiúsculas.
# .lower()       Converte para minúsculas.
# .title()       Coloca a primeira letra de cada palavra em maiúscula.
# .capitalize()  Coloca a primeira letra em maiúscula e o restante em minúsculas.
# .strip()       Remove espaços das extremidades.
# .replace()     Substitui partes do texto.
# .center()      Centraliza o texto.
# .ljust()       Alinha à esquerda.
# .rjust()       Alinha à direita.
# .split()       Divide o texto em uma lista.
# .count()       Conta ocorrências de um texto.
# .find()        Localiza a posição de um texto.
# .startswith()  Verifica como o texto começa.
# .endswith()    Verifica como o texto termina.
# .isalpha()     Verifica se contém apenas letras.
# .isdigit()     Verifica se contém apenas dígitos.
# .isalnum()     Verifica se contém apenas letras ou números.
# .isspace()     Verifica se contém apenas caracteres de espaço em branco.


materia = "matematica"
esporte = "futebol"

print(len(materia))

print(materia + " " + esporte)
print("julia " * 3)


texto_o = "Olá"
texto_o += " Mundo"

print(texto_o)


variavel = "Mariana"

print("MA" not in variavel)


variavel = "Amadeu"
variavel_u = "Amadseu"

print(variavel_u != variavel)