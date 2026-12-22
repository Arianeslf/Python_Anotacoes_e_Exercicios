# Encapsulamento permite controlar o acesso e a modificação
# dos atributos de um objeto por meio de métodos.
# Seu objetivo é preservar a consistência dos dados
# e evitar alterações indevidas.

# Crie uma classe chamada ContaBancaria contendo:

# Atributos:
# - titular — público.
# - __saldo — privado.
# Métodos:
# - consultar_saldo() — retorna o saldo.
# - depositar(valor) — acrescenta dinheiro ao saldo, somente se o valor for maior que zero.
# - sacar(valor) — retira dinheiro, verificando se o valor é positivo e se existe saldo suficiente.

# class Produto:
#     def __init__(self, nome, estoque):
#         self.nome = nome
#         self.__estoque = estoque

#     def consultar_estoque(self):
#         return self.__estoque


# produto = Produto("Sabonete", 20)

# print(produto.consultar_estoque())

# ========================================
#              CONTA BANCÁRIA
# ========================================
# Titular: Ana Beatriz
# Saldo inicial: R$ 500.00

# Depósito de R$ 200.00 realizado com sucesso!
# Saque de R$ 100.00 realizado com sucesso!
# Saldo insuficiente para sacar R$ 1000.00!

# ========================================
#                  RESUMO
# ========================================
# Titular: Ana Beatriz
# Saldo atual: R$ 600.00
# ========================================

class ContaBancaria():
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo

    def consultar_saldo(self):
        return self.__saldo

    def depositar_valor(self, deposito):
        if deposito <= 0:
            print("Valor inválido! O depósito deve ser maior que zero.")
        else:
            self.__saldo += deposito
            print(f"Depósito de R$ {deposito:.2f} realizado com sucesso!")

    def sacar(self, saque):
        if saque <= 0:
            print("O valor do saque deve ser maior que zero!")
        elif saque > self.consultar_saldo():
            print(f"Saldo insuficiente para sacar R$ {saque:.2f}!")
        else:
            self.__saldo -= saque
            print(f"Saque de R$ {saque:.2f} realizado com sucesso!")

    def __validar_valor(self, valor):
        return valor > 0 


    def apresentar(self):
        saldo_valor = self.consultar_saldo()
        print("="*40)
        print("CONTA BANCÁRIA".center(40))
        print("="*40)
        print(f"Titular: {self.titular}")
        print(f"Saldo Inicial: {saldo_valor}")

        

conta_bancaria = ContaBancaria("Ana Beatriz", 500)
conta_bancaria.apresentar()
conta_bancaria.depositar_valor(20)
conta_bancaria.sacar(30)
conta_bancaria.sacar(770)
print("="*40)
print("RESUMO".center(40))
print("="*40)
print(f"Titular: {conta_bancaria.titular}")
print(f"Saldo Atual: {conta_bancaria.consultar_saldo():.2f}")




# - Parâmetro: informação necessária para executar o método naquele momento.
# - Atributo (self): informação que precisa permanecer armazenada no objeto.

# Nem todos os parâmetros precisam ser transformados em atributos.
# Utilizamos self quando precisamos armazenar uma informação
# no objeto para acessá-la posteriormente.
# Se a informação é utilizada apenas em uma operação,
# podemos trabalhar diretamente com o parâmetro recebido.





# 1. Métodos privados
# São métodos destinados ao funcionamento interno de uma classe. Assim como os atributos privados, utilizamos dois underlines (__) antes do nome.


# Métodos privados são utilizados para operações internas da classe.
# São definidos com dois underlines antes do nome.
# Podem ser chamados internamente utilizando self.__nome_metodo().
# Não representam uma proteção absoluta em Python.

# Criando um método privado de validação

def __validar_valor(self, valor):
    return valor > 0

# Agora podemos utilizar essa validação dentro de outros métodos:

# if self.__validar_valor(valor):
#     print("Valor válido!")
# else:
#     print("Valor inválido!")

# Também podemos utilizar not para verificar se o valor é inválido:

# if not self.__validar_valor(valor):
#     print("Valor inválido!")

# Por que utilizar métodos privados?
# - Evitar repetição de código.
# - Organizar as responsabilidades.
# - Centralizar regras de validação.
# - Indicar que determinado método é destinado ao uso interno.




class Aluno:
    def __init__(self, nome, nota=0):
        self.nome = nome 
        if self.__validar_nota(nota):
            self.__nota = nota
        else:
            raise ValueError("nota invalida!")

    def __validar_nota(self, nota):
        return 0 <= nota <= 10 

    def registrar_nota(self):
        nota = float(input("Digite sua nota aqui: "))
        if self.__validar_nota(nota):
            self.__nota = nota
            return True
        else:
            return False

    def consulta_nota(self):
        return self.__nota

    def verificar_situacao(self):
        if self.__nota >= 7:
            return "Aprovado"
        elif self.__nota >= 5:
            return "Recuperação"
        else:
            return "Reprovado"

    def apresentar(self):
        print(f"Nome: {self.nome}")
        print(f"Nota { self.consulta_nota()} registrada com sucesso!")
        print(f"Situação: { self.verificar_situacao()}!")


        
alunos = Aluno("Ana")

if alunos.registrar_nota():
    alunos.apresentar()
else:
    print("Nota inválida!")


# treino


class MinhaClasse:
    def __init__(self) -> None:
        self.valor = None
        
# - __init__: inicializa o objeto.
# - __valor: atributo privado.
# - None: indica que inicialmente não existe um valor definido.
# - -> None: indica que o método não retorna um valor útil.

my_class = MinhaClasse()

# Nesse momento, o objeto é criado com o atributo __valor igual a None.

my_class.valor = 3

print(my_class.valor)