# Faça o programa da Tabuada usando comando for

numero = int(input("Digite um número para a tabuada: "))

print("=" * 20)
print(f"*** Tabuada do {numero} ***")
print("=" * 20)

for i in range(1, 11):
    total = numero * i
    print(f"{i} X {numero} = {total}")

print("=" * 20)