# Nesse programa vamos estudar a estrutura de repetição while
# com o operador break. Nesse programa um professor terá
# que digitar as notas de um aluno. Para interromper o loop
# de digitação de notas, ele deve digitar -1

contador = 0
soma_notas = 0
media = 0

while True:
    nota = float(input("Digite a nota do aluno ou -1 para encerrar: "))
    if nota == -1:
        break
    soma_notas = soma_notas + nota
    contador = contador + 1

media = soma_notas / contador
print(f"A média do aluno foi {media} ")

