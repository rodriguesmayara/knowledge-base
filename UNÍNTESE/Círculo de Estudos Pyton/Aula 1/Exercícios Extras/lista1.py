#ATIVIDADE 1
#Entrada 
nome = input("Qual seu nome? ")
ano = int(input("Qual ano você nasceu? "))
#Processamento
idade = (2026 - ano)
#Saída
print(f"Bem vindo (a), {nome}! Você terá {idade} anos até o final de 2026!")

#ATIVIDADE 2
#Entrada
n1 = float(input("Digite o número: "))
n2 = float(input("Digite o número: "))
#Processamento
soma = (n1 + n2)
sub = (n1 - n2)
multi= (n1 * n2)
div = (n1 / n2)
#Saída
print(f"{nome}, aqui está suas operações envolvendo {n1} e {n2}! SOMA:{soma} SUBTRAÇÃO:{sub} MULTIPLICAÇÃO:{multi} DIVISÃO:{div}")

#ATIVIDADE 3
#Entrada
nota = float(input("Qual foi a sua nota na prova? "))
#Processamento e Saída
if nota >= 9 and  nota <= 10:
    print(f"Execelente, {nome}!")
elif nota >= 7 and nota < 9:
    print(f"Bom, {nome}!")
elif nota >= 5 and nota < 7:
    print(f"Regular, {nome}!")
elif nota < 5 and nota >= 0:
    print(f"Insuficiente, {nome}!")
else:
    print(f"Digite um valor de nota válido, {nome}")

#ATIVIDADE 4
#Entrada
n1 = float(input("Digite o número: "))
#Processamento e Saída
if (n1 % 2 == 0):
    print(f"{nome}, {n1} é par!")
else:
    print(f"{nome}, {n1} é ímpar!")

#ATIVIDADE 5
#Entrada
preco = float(input("Qual o valor do produto desejado? "))
pagamento = int(input("Digite a forma de pagamento: [1] à vista ou [2] parcelado "))
#Processamento
avista = (preco*0.9)
#Saída
if pagamento == 1:
    print(f"O preço à vista será R$ {avista} reais.")
elif pagamento == 2:
    print(f"O preço final parcelado será {preco} reais.")
else:
    print("Digite uma opção válida!")