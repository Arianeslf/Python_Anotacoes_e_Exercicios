# 1. Classes e objetos
# - Classe: modelo que define as características e comportamentos dos objetos.
# - Objeto: instância criada a partir de uma classe.
# - Instanciação: processo de criação de um objeto.


class Pessoa:
    pass

pessoa_1 = Pessoa()
pessoa_2 = Pessoa()


pessoa_1.nome = "Tiago"
pessoa_1.idade = 22

pessoa_2.nome = "Amanda"
pessoa_2.idade = 12


print(pessoa_1.nome)
print(pessoa_1.idade)

print(pessoa_2.nome)
print(pessoa_2.idade)

# Nesse exemplo, temos uma classe chamada Pessoa e dois objetos diferentes, 
# cada um com suas próprias informações.


# 2. Atributos e métodos
# - Atributos: características ou informações de um objeto.
# - Métodos: ações que um objeto pode realizar.

class Minhaclasse:

    def metodo_1(self):
        # esse self confirma que esse método está dentro da classe
        print("minha ação 1")


# classes não realizam ações por si só 

objeto = Minhaclasse()

objeto.metodo_1()

# Entenda as duas últimas linhas:
# - objeto = MinhaClasse() — cria uma instância da classe.
# - objeto.metodo_1() — executa o método dessa instância.


class Pessoa:
    def apresentar(self):
        print(f"Meu nome é {self.nome}")


pessoa = Pessoa()

pessoa.nome = "Milena"
pessoa.idade = 11

pessoa.apresentar()

# Código	        Significado
# nome	            Atributo
# idade 	        Atributo
# apresentar()	    Método
# self	            Referência ao próprio objeto


class Produto:

    def apresentar(self):
        print(f"Produto registrado: {self.nome} por R$ {self.preco:.2f}")


produto = Produto()


produto.nome = "Esponja"
produto.preco = 12.99

produto.apresentar()

# self representa o próprio objeto e permite acessar 
# seus atributos e métodos dentro da classe.

# Nesse exemplo, o professor está demonstrando 
# como um método pode executar ações e retornar um valor, assim como uma função comum

class MinhaClasse:

    def metodo_1(self):
        print("Minha ação 1")
        print("Minha ação 2")
        return "Olá Mundo"


minha_classe = MinhaClasse()

response = minha_classe.metodo_1()

print(response)

# Aqui acontecem três coisas:
# - Executa o primeiro print().
# - Executa o segundo print().
# - Retorna "Olá Mundo" e armazena esse valor na variável response.

# Comando	Finalidade
# print()	Exibe uma informação no terminal.
# return	Devolve um valor que pode ser armazenado e reutilizado.


# O __init__ é um método especial de inicialização,
# executado automaticamente durante a instanciação do objeto.

class Produto:
    def __init__(self, nome, preco): #metodo construtor
        self.nome = nome
        self.preco = preco

    def apresentar(self):
        print(f"{self.nome}: R$ {self.preco}")


produto = Produto("Esponja", 12.99)

produto.apresentar()


# desafio


class Cliente:
    def __init__(self, nome, idade, cidade):
        self.nome = nome 
        self.idade = idade
        self.cidade = cidade 

    def apresentar(self):
        print(f"{self.nome} tem {self.idade} anos e mora em {self.cidade}.")

    def fazer_aniversario(self):
        self.idade += 1        


cliente_1 = Cliente("Ariane", 14, "São Paulo")
cliente_2 = Cliente("Julia", 11, "São Paulo")

cliente_1.apresentar()
cliente_1.fazer_aniversario()
cliente_1.apresentar()

cliente_2.apresentar()
cliente_2.fazer_aniversario()
cliente_2.apresentar()


# 1. Inicializando os atributos

class MinhaClasse:
    def __init__(self, info):
        self.atributo_1 = "meu atributo"
        self.atributo_2 = [1, 2, "a"]
        self.new_atribute = info
        print(self.new_atribute)

        # Nem todos os atributos precisam ser recebidos como parâmetros.
        # Você também pode definir valores diretamente dentro do __init__.

    def metodo_1(self):
        print("minha acao1")
        print("minha acao2")
        print(self.atributo_2)
        return "Ola Mundo"


minha_classe = MinhaClasse("info aqui no construtor")

response = minha_classe.metodo_1()
print(response)

# Lembre-se da ordem:
# 1. Definir a classe.
# 2. Criar o objeto.
# 3. Executar seus métodos.


# 1. Atributos de classe e de instância
# A principal diferença está em a quem pertence a informação.


class Funcionario:

    empresa = "CNIA"

    def __init__(self, nome, cargo):
        self.nome = nome
        self.cargo = cargo


funcionario_1 = Funcionario("Jose", "Analista de Dados" )
funcionario_2 = Funcionario("Ana", "RH" )

print(funcionario_1.nome)
print(funcionario_2.nome)

print(funcionario_1.empresa)
print(funcionario_2.empresa)

# Atributo	 Tipo	     Pertence a
# empresa	 Classe	     Classe Funcionario
# nome	     Instância	 Cada funcionário
# cargo      Instância	 Cada funcionário

# Atributos de classe pertencem à classe e são compartilhados
# por padrão entre seus objetos.
# Podem ser utilizados para armazenar valores comuns,
# configurações e contadores.

class Funcionario:

    total_funcionarios = 0

    def __init__(self, nome):
        self.nome = nome
        Funcionario.total_funcionarios += 1


funcionario1 = Funcionario("Ana")
funcionario2 = Funcionario("Pedro")
funcionario3 = Funcionario("Julia")

print(Funcionario.total_funcionarios)



class Produto:

    total_produtos = 0

    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        Produto.total_produtos += 1
    def apresentar(self):
        print(f"Produto: {self.nome} Preço: {self.preco}")



produto1 = Produto("Sabonete" , 12.34)
produto2 = Produto("Leite" , 19.99)


produto1.apresentar()
produto2.apresentar()

print(f"tem {Produto.total_produtos} produtos cadastrados na loja.")

        

# Um método pode chamar outro método da mesma classe utilizando self.

class Produto:
    def __init__(self, nome):
        self.nome = nome

    def apresentar(self):
        print(f"Produto: {self.nome}")

    def cadastrar(self):
        print("Produto cadastrado com sucesso!")
        self.apresentar()


produto = Produto("Sabonete")

produto.cadastrar()

# Para chamar outro método dentro da classe, utilize self.nome_do_metodo().


# Um arquivo CSV armazena informações em formato de tabela, por exemplo:
# 5. Qual é a vantagem da POO nesse caso?
# Você pode criar objetos responsáveis por arquivos diferentes.


class GerenciadorCSV:
    def __init__(self, caminho):
        self.caminho = caminho

    def inserir_dados(self, dados):
        print(f"Inserindo {dados} em {self.caminho}")

    def ler_dados(self):
        print(f"Lendo dados de {self.caminho}")


arquivo = GerenciadorCSV("clientes.csv")

arquivo.inserir_dados("Ana, 23, São Paulo")
arquivo.ler_dados()


clientes = GerenciadorCSV("clientes.csv")
produtos = GerenciadorCSV("produtos.csv")

clientes.ler_dados()
produtos.ler_dados()


# Atividade – Classe Pessoa


class Pessoa:
    def __init__(self, altura, idade):
        self.altura = altura
        self.idade = idade

    def correr(self, distância):
        print(f"A distância Percorrida foi {distância} km ")
        
    def comer(self, comida):
        print(f"A pessoa comer uma {comida} ")



pessoa = Pessoa(1.56, 23)

print(f"Altura: {pessoa.altura} m")
print(f"Idade: {pessoa.idade} anos")

pessoa.correr(6)
pessoa.comer("Salada de frutas")

# Guarde esta diferença:
# Código	                   O que faz
# Pessoa(1.56, 23)	           Cria um objeto.
# pessoa.correr(6)	           Executa um método do objeto.
# self.distancia = distancia   Armazena a informação no objeto.
# print(distancia)	           Exibe o parâmetro recebido.

# Crie um programa que:
# 1. Tenha uma variável global estoque com valor 50.
# 2. Tenha uma função adicionar() que acrescente 10 produtos.
# 3. Execute a função três vezes.
# 4. Exiba o estoque final.

estoque = 50

def adicionar():
    global estoque
    estoque += 10
    print(estoque)


adicionar()
adicionar()
adicionar()

print(estoque)

# Crie uma classe chamada Produto que possua:
# - Atributo nome.
# - Atributo preco.
# - Atributo estoque.
# - Método apresentar() para exibir as informações.


class Produto:

    loja = "Mercado Araujo"
    total_produtos = 0

    def __init__(self, nome, preco, estoque):
        self.nome = nome 
        self.preco = preco
        self.estoque = estoque
        Produto.total_produtos += 1


    def adicionar_estoque(self, quantidade):
        if quantidade <= 0:
            print("A quantidade deve ser maior que zero!")
        else:
            self.estoque += quantidade

    def remover_estoque(self, quantidade):
        if quantidade <= 0:
            print("A remoção de quantidade deve ser maior que zero!")
        elif quantidade <= self.estoque:
            self.estoque -= quantidade
        else:
            print("Estoque Insuficiente!")

    def valor_total(self):
        return self.preco * self.estoque
    
    def apresentar(self):
        resultado = self.valor_total()
        print(f"A nossa loja tem {self.nome} custando por R$ {self.preco}")
        print(f"Temos estoque de {self.estoque} unidades")
        print(f"Valor total do estoque: R$ {resultado}")

    @classmethod
    def mostrar_total(cls):
        print(f"tem {cls.total_produtos} produtos cadastrados na loja.")

    @classmethod
    def alterar_loja(cls, nome_loja):
        cls.loja = nome_loja

    @staticmethod
    def validar_preco(preco):
        if preco >= 0:
            return True
        else:
            return False


produto = Produto("Sabão em Pó", 12.35, 23)
produto_1 = Produto("leite em po", 15.99, 33)
produto_2 = Produto("Amendoin", 10.00, 23)

produto.remover_estoque(6)
produto.apresentar()
produto_1.apresentar()
produto_2.apresentar()

Produto.alterar_loja("Mercado Menezes")
print(f"Loja: {Produto.loja}")

Produto.mostrar_total()



print(Produto.validar_preco(12.35))
print(Produto.validar_preco(-5))
print(Produto.validar_preco(0))

# Resumo dos três tipos de métodos

# Tipo	                 Parâmetro	              Finalidade                           Seu exemplo
# Instância             	self	           Acessar o objeto.	               adicionar_estoque()
# Classe                     cls	            Acessar a classe.	                  alterar_loja()
# Estático	          Nenhum obrigatório	  Realizar operações independentes.	      validar_preco()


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

class ContaBancaria():
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo

    def consultar_saldo(self):
        return self.__saldo
    print("oi")


conta_bancaria = ContaBancaria("Ana Beatriz", 600)

conta_bancaria.consultar_saldo()
# print(conta_bancaria.consultar_saldo())


