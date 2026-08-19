# Nesse programa vamos receber as notas de um
# aluno, calcular sua média e imprimir a média
# do aluno

print("=" * 40)
print("*** Escola Celso Charuri ***")
print("=" * 40)
nome_aluno = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a nota 1 do aluno: "))
nota2 = float(input("Digite a nota 2 do aluno: "))
nota3 = float(input("Digite a nota 3 do aluno: "))
nota4 = float(input("Digite a nota 4 do aluno: "))
media = (nota1 + nota2 + nota3 + nota4) / 4

print("O aluno", nome_aluno, 
      "obteve a média", media)
