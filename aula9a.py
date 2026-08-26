# Nesse programa vampos estudar a estrutura de repetição 
# while e o comando break para interromper o loop.

contador = 1

while contador <= 10:
    print(f"Contador: {contador}")
    contador = contador + 1
    if contador == 6:
        break

print("=" * 30)