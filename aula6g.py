# Nesse programa vamos verificar a temperatura em graus
# celsius e imprimir a sensação térmica.

temp = int(input("Digite a temperatura etual: "))
if temp >= 28:
    print("Hoje está quente.")
elif temp >= 20:
    print("Hoje está agradável.")
elif temp >= 10:
    print("Hoje está frio.")
else:
    print("Hoje está congelando.")