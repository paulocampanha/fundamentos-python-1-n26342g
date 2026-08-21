# Você foi contrado pelas Lojas Marabia para desenvolver 
# um programa que será usado pelo vendedor. Seu programa
# deve pedir o nome do produto que o cliente está comprando,
# o valor do produto e o número de parcelas. 
# O cliente só pode comprar em até 10 parcelas.
# Em seguida seu programa deve imprimir um pequeno relatório 
# como abaixo. 
# Produto: Notebook Dell
# Preço: R$ 2000.00
# Parcelas: 4
# Parcela 1: R$ 500.00
# Parcela 2: R$ 500.00
# Parcela 3: R$ 500.00
# Parcela 4: R$ 500.00
# Dica 1: while contador <= parcelas:
# Dica 2: print(f"Parcela {contador}: R$ {valor_parcela:.2f}")

print("=" * 50)
print("***** Lojas Marabia *****")
print("=" * 50)
print("--- Terminal da Loja ---")
produto = input("Digite o nome do Produto: ")
valor_produto = float(input("Digite o valor do Produto: "))
parcelas = int(input("Digite o número de Parcelas: "))
valor_parcela = valor_produto / parcelas
contador = 1
print("=" * 50)
print("***** Relatório da Venda *****")
print("=" * 50)
print(f"Produto: {produto}")
print(f"Preço: R$ {valor_produto:.2f}")
print(f"Parcelas: {parcelas}")
print("=" * 50)

while contador <= parcelas:
    print(f"Parcela {contador}: R$ {valor_parcela:.2f}")
    contador = contador + 1

print("=" * 50)
