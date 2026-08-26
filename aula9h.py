

notas = []
soma_notas = 0
media = 0
contador = 0
while True:
    nota = float(input("Digite a noa do aluno: "))
    notas.append(nota)
    resposta = input("Deseja lançar outra nota s/n")
    if resposta.lower() == "n":
        break
    soma_notas = soma_notas + notas
    contador = contador + 1

media = soma_notas / contador
print(f"Média do aluno {media:.2f}")

