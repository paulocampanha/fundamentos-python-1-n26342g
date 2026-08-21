# Nesse programa vamos imprimir o vencimento de cada
# parcela

dia_venc = 15
mes_venc = 9
ano_venc = 2026
valor_parcela = 500.00
parcelas = 20

contador = 1

while contador <= parcelas:
    print(f"Venc.: {dia_venc}/{mes_venc}/{ano_venc}: R$ {valor_parcela:.2f}")
    contador = contador + 1
    mes_venc = mes_venc + 1
    if mes_venc > 12: 
        mes_venc = 1
        ano_venc = ano_venc + 1