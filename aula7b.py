# Nesse programa vamos verificar a idade da pessoa e 
# autorizar a doação de sangue. Para doar sangue a pessoa
# precisar ter entre 18 e 59
from datetime import date

ano_nascimento = int(input("Digite o ano do seu nascimento: "))
ano_atual = date.today().year
idade = ano_atual - ano_nascimento

if idade >= 18 and idade <= 59:
    print("Dirija-se ao balcão de triagem.")
else: 
    print("Você não pode doar sangue")

