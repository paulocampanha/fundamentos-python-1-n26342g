# Nesse programa vamos usar a estrutura de repetição while
# para imprimir uma tabuada

contador = 1
numero = int(input("Digite um número para a tabuada: "))

print("=" * 20)
print(f"*** Tabuada do {numero} ***")
print("=" * 20)

while contador <= 10:
    total = contador * numero
    print(f"{contador} X {numero} = {total}")
    contador = contador + 1
print("=" * 20)
