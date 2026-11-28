condicao = True

while condicao:
    teste = input("Diga um número maior que 5000 para encerrar: ")
    teste = int(teste)
    if teste > 5000:
        condicao = False
    
print("Programa encerrado")