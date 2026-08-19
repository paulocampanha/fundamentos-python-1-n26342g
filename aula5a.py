# Nesse programa vamos criar uma calculadora de
# 7 operações

print("=" * 34 )
print("--- Calculadora de 7 Operações ---")
print("=" * 34)
num1 = int(input("Digite um número inteiro: "))
num2 = int(input("Digite outro número inteiro: "))
print("Você digitou os números: ", 
      num1, "e", num2)
soma = num1 + num2
print("A soma dos números é", soma)
sub = num1 - num2
print("A subtração do primeiro número pelo segundo número é", sub)
mult = num1 * num2
print("A multiplicação dos número é", mult)
div = num1 / num2
print("A divisão do primeiro número pelo segundo número é", div)
div_int = num1 // num2
print("A divisão inteira do primeiro número pelo segundo número é", div_int)
resto_div = num1 % num2
print("O resto da divisão do primeiro número pelo segundo número é", resto_div)
exp = num1 ** num2
print("A potência do primeiro número elevado ao segundo número é", exp)


