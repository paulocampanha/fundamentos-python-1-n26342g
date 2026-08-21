# Nesse programa vamos estudar o operador lógico and
# para verificar se uma pessoa deve fazer o alistamento
# militar

nome = input("Digite se nome: ")
ano_nascimento = int(input("Digite o ano do seu nascimento: "))
sexo = input("Digite seu sexo M/F: ")
ano_atual = 2026
idade = ano_atual - ano_nascimento

if idade == 18 and sexo == "M":
    print(f"{nome}, dirija-se a junta militar para fazer seu alistamento")
elif not sexo == "M":
    print("Mulheres não são obrigadas a fazer o alistamento militar")
elif idade <= 17 or idade >= 19:
    print("Você não está em idade militar.")