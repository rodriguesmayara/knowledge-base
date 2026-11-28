nome = "Mayara"
idade = 28
altura = 1.71

print(f" Bem vindo (a), {nome} que tem {idade} anos e {altura} metros de altura!")

n1 = int(input("Digite um número: "))
n2 = int(input("Digite um número: "))

print(f"A soma de {n1} com {n2} é " + str(n1 + n2))

#Conversor de Plantão
n1 = int(input("Digite a quantidade de horas trabalhadas: "))
n2 = float(input("Qual valor da hora? "))
total = (n1*n2)

print(f"Você ganhou R$ {total:.2f} no dia de hoje!")

#Calculadora de Descontos Progressivos 
valor1 = float(input("Qual valor do projeto? "))

if valor1 > 0 and valor1 < 500:
    print(f"Você já tem o menor orçamento! O valor final do projeto será {valor1}")
elif valor1 >= 500 and valor1 <= 1500:
    final = (valor1*0.95)
    print(f"Você ganhou 5% de desconto! O valor final do projeto será {final} ao invés de {valor1}")
elif valor1 > 1500: 
    final = (valor1*0.90)
    print(f"Você ganhou 10% de desconto! O valor final do projeto será {final} ao invés de {valor1}")
else:
    print("Digite um valor válido!")

#Triagem de Atendimento
idade = int(input("Digite a sua idade: "))

if idade >= 60:
    print("Atendimento Prioritário!")
elif idade >= 0 and idade < 60:
    prioridade = input("Você está gestante ou é PCD? Digite [sim] ou [não] ")

    if (prioridade == "sim"):
        print("Atendimento Prioritário!")
    elif (prioridade == "não"):
        print("Atendimento Normal!")
    else:
        print("Digite uma opção válida!")
else:
    print("Atendimento Normal!")


