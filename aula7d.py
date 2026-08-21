# Nesse programa vamos classificar algumas frutas

fruta = input("Digite sua fruta favorita: ")

if fruta.lower() == "morango" or fruta.lower() == "cereja" or fruta.lower() == "amora":
    print("Essa fruta é da família de frutas vermelhas.")
elif fruta.lower() == "laranja" or fruta.lower() == "mexirica" or fruta.lower() == "limão" :
    print("Essa fruta é da família de frutas cítricas.")
else:
    print("Essa fruta não tem família específica.")