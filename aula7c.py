# Nesse programa vamos verificar se o pagamento
# foi feito por cartão de crédito, pix ou dinheiro

valor = float(input("Digite o valor: "))
print("Escolha a forma de pagamento:")
forma_pagamento = int(input("1 - PIX | 2 - CARTÃO DE CRÉDITO | 3 - DINHEIRO: "))

if forma_pagamento == 1 or forma_pagamento == 2:
    print("Contactando operadora do banco...")
else:
    print("Pagamento efetuado na entrega.")
