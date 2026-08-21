'''
Crie um programa em Python que solicite a idade de uma pessoa e informe se ela é:
Criança: menor de 12 anos.
Adolescente: de 12 a 17 anos.
Adulto: de 18 a 59 anos.
Idoso: 60 anos ou mais.
Desafio
Informar se a idade digitada for um número negativo como  inválida.
'''

idade = int(input("Digite sua idade: "))

if idade < 0:
    print("Idade Inválida.")
elif idade <= 12:
    print("Você é uma criança.")
elif idade <= 17:
    print("Você é um adolescente.")
elif idade <= 59:
    print("Você é um adulto.")
else: 
    print("Você é um idoso.")

if idade >= 60:
    print("Você é um idoso.")
elif idade >= 18:
    print("Você é adulto.")
elif idade >= 12:
    print("Você é adolescente.")
elif idade >= 0:
    print("Você é criança.")
else:
    print("Idade inválida") 