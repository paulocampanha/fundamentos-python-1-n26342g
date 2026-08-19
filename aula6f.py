# Nesse programa vamos estudar a estrutura de desvio 
# condicional com varias alterantivas usando o comando
# if elif else

nota1 = float(input("Digite a nota 1 do aluno: "))
nota2 = float(input("Digite a nota 2 do aluno: "))
nota3 = float(input("Digite a nota 3 do aluno: "))
nota4 = float(input("Digite a nota 4 do aluno: "))
media = (nota1 + nota2 + nota3 + nota4) / 4
print(f"A média do aluno foi {media:.1f}")

if media >= 9:
    print(f"O aluno foi APROVADO COM LOUVOR.")
elif media >= 6:
    print(f"O aluno foi APROVADO.")
elif media >= 3:
    print(f"O aluno ficou de RECUPERAÇÃO.")
else:
    print(f"O aluno foi REPROVADO.")