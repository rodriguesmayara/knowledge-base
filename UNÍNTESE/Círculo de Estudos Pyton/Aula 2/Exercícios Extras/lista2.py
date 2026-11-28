#Recapitulação
for n in range(0, 21, 2):
    print(n)

cont = 10
while cont >= 1:
    print (cont)
    cont = cont - 1
print("Fogo!")

#Normal
num = int(input("Digite o número desejado: "))
for n in range(1, 11):
    print(f"{num} X {n} = {num*n}")

nota = float(input("Digite a nota: "))
while nota < 0 or nota > 10:
    print("Nota inválida")
    nota = float(input("Digite novamente a nota: "))
print(f"Nota {nota} aceita!")

#Desafios
total = 0                                              
while True:                                            
    preco = float(input("Digite o preço do produto: "))
    if preco == 0:                                    
        break                                          
    elif preco < 0:                                    
        print("Valor ignorado!")                       
        continue                                       
    total += preco                                     
print(f"Sua compra deu R$ {total:.2f} reais.")

naruto = 100

while naruto > 0:
    print(f"\nChakra atual: {naruto}")
    jutsu = int(input("Escolha seu jutsu: [1] Clone das Sombras (-25) | [2] Rasengan (-40) | [0] Descansar e Sair: "))

    if jutsu == 1:
        if 25 > naruto:
            print("Você não tem chakra suficiente para esse jutsu!")
        else:
            naruto -= 25
            print(f"Clone das Sombras usado! Chakra restante: {naruto}")
    elif jutsu == 2:
        if 40 > naruto:
            print("Você não tem chakra suficiente para esse jutsu!")
        else:
            naruto -= 40
            print(f"Rasengan usado! Chakra restante: {naruto}")
    elif jutsu == 0:
        print("Bom descanso, ninja!")
        break
    else:
        print("Opção inválida!")
if naruto == 0:
    print("Seu chakra acabou, vá descansar!")
