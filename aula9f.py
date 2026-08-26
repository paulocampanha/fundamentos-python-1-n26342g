# Nesse programa valor separar as letra de uma palavra
# usando a estrutura de repetição for

palavra = input("Digite uma palavra: ")
vogais = ["a", "e", "i", "o", "u"]

for letra in palavra:
    if letra.lower() in vogais:
        print(f"{letra} - VOGAL")
    else:
        print(f"{letra} - CONSOANTE")
        
    
