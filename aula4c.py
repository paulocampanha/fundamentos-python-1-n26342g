print("==========================")
print("--- Folha de Pagamento ---")
salario = float(input("Digite o salario do funcionário: "))
aumento = float(input("Digite a porcentagem do aumento: "))
valor_aumento = salario * aumento / 100
novo_salario = salario + valor_aumento
print("Seu novo salario é R$", novo_salario)
