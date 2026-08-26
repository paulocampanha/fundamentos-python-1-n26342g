# Nesse programa vamos estudar as funções do python

# Função sem parâmetro e sem retorno
def saudacao():
    print("Curso de Python")
    print("Olá, aluno!")

def linha1():
    print("=" * 30)

def linha2():
    print("-" * 30) 

#Função com parâmetro
def saudacao2(nome):
    print(f"Olá, {nome}")

def calcular_idade(ano_atual, ano_nasc):
    idade = ano_atual - ano_nasc
    resposta = input("Já fez aniversário esse ano S/N? ")
    if resposta.upper() == "N":
        idade = idade - 1
    print(f"Sua idade é {idade}")

linha1()
saudacao()
linha2()
nome = input("Digite seu nome: ")
ano_atual = int(input("Digite o ano atual: "))
ano_nasc = int(input("Digite o ano do seu nascimento: "))
linha2()
saudacao2(nome)
calcular_idade(ano_atual, ano_nasc)
linha1()


