#Entrada dos Dados
nome = input("Nome do aluno: ")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))

#Processamento
media = (n1 + n2) / 2
print(f"A média de {nome} foi {media}")

#Saída
if media >= 7:
    print("Aprovado!")
elif media >= 5:
    print("Recuperação!")
else:
    print("Reprovado!")