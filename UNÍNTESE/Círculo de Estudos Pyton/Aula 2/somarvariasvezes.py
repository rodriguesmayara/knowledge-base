numero_1 = 1
numero_2 = 2
multiplicador = int(input("Diga quantas vezes você quer somar: "))
soma = 0 

for i in range(0, multiplicador):
    soma = soma + numero_1 + numero_2

print(f"Valor final da soma {soma}")