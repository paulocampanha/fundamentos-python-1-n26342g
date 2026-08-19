# Nesse programa vamos estudar a estrutura de desvio 
# condicional com duas alternativas. Se a primeira for
# falsa o programa adota a segunda opção.

candidato = input("Digite o nome do canditado a Presidência da República do Brasil: ")
idade = int(input(f"Digite a idade de {candidato}: "))

if idade >= 35:
    print(f"O candidato {candidato} pode se candidatar.")
else:
    print(f"O canditado {candidato} não pode se candidatar.")
print("=" * 50)