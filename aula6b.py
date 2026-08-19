# Nesse programa vamos estudar o uso do desvio condicional
# if. Nosso programa deve verificar a idade do aluno, caso
# ele seja menor de idade, deve imprimir a mensagem
# "Aluno menor de idade. Necessário a presença dos pais ou
# responsável"

print("=" * 50)
print("*** Senai Guarulhos Dutra ***")
print("=" * 50)
nome = input("Digite o nome do aluno: ")
idade = int(input("Digite a idade do aluno: "))
if idade < 18:
    print("Aluno menor de idade.")
    print("Necessário a presença dos Pais ou Responsável")
    responsavel = input("Digite o nome do responsável: ")
print(f"Aluno {nome} cadastrado com sucesso.")