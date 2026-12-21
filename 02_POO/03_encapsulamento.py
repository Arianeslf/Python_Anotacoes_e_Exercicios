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




