# Você foi contrato para elaborar um programa para um 
# brinquedo infantil em um Shooping Center. Seu programa
# deve verificar se o cliente tem menos de 12 anos e
# altura inferior à 1.5 metros. Em seguida deve imprimir
# a mensagem de acordo com o teste lógico:
# Divirta-se no brinquedo.
# Você não tem os requisitos para esse brinquedo.

idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))

if idade <= 12 and altura <= 1.5:
    print("Divirta-se no brinquedo.")
else: 
    print("Você não tem os requisitos para esse brinquedo.")

