# Nesse programa vamos estudar o uso de listas

fruta = "Melão"
frutas = ["maçã", "banana", "pera", "uva"]

print(frutas)
print(
f"Eu não gosto de {frutas[0]}, mas gasto de {frutas[1]}")

frutas[0] = "Melão"
print(frutas)

frutas.append("Melancia")
print(frutas)

frutas.insert(1, "Laranja")
print(frutas)

frutas.remove("Melancia")
print(frutas)

frutas.pop(0)
print(frutas)

print(frutas[1:4])

