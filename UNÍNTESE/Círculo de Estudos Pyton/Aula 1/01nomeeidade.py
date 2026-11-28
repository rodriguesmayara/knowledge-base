#Entrada dos Dados
nome = input("Nome: ")
idade = int(input("Idade: "))

#Processamento
print(f"Bem-vindo (a), {nome}!")

#Saída
if idade < 18:
    print("Menor de idade.")
else:
    print("Maior de idade.")