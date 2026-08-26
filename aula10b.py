# Nesse programa vamos estudar o uso de funções em python

# Função com retorno
def somar(x, y):
    soma = x + y
    return soma

def subtrair(x, y):
    sub = x - y
    return sub

def multiplicar(x, y):
    mult = x * y
    return mult

def dividir(x, y):
    div = x / y
    return div

def linha():
    print("=" * 30)

linha()
print("*** Calculadora ***")
linha()
num1 = float(input("Digite um número: "))
operacao = input("Digite a operação desejada (+, -, x, :)")
num2 = float(input("Digite outro número: "))
resultado = 0

if operacao == "+":
    resultado = somar(num1, num2)
elif operacao == "-":
    resultado = subtrair(num1, num2)
elif operacao == "x":
    resultado = multiplicar(num1, num2)
elif operacao == ":" :
    resultado = dividir(num1, num2)
else:
    print("Operação matemática inválida")

print(f"Resultado: {resultado}")