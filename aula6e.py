# Nesse programa vamos fazer a equiparação salarial dos
# funcionários usando o comando if else

salario = float(input("Digite o salário: "))

if salario <= 5000:
    novo_salario = salario + (salario * 0.10)
else:
    novo_salario = salario + (salario * 0.05)

print(f"Novo salario: R$ {novo_salario:.2f}.")