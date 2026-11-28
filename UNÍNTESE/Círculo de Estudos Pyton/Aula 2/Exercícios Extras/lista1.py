#ATIVIDADE 1
for n in range(1, 21):
    print(n)
#ATIVIDADE 2
tab = int(input("Digite qual tabuada você quer consultar: "))
for i in range(1, 11):
    conta = (i*tab)
    #print(conta)
    print(f"{tab} x {i} = {conta}")

#ATIVIDADE 3
soma = 0
for i in range(0, 101, 2):
    soma = soma + i 
    #soma += i
print(soma)

#ATIVIDADE 4
senha = "@Mayrodsil21"
tentativas = 0

while tentativas <= 2:
    valor = input("Digite a sua senha: ")
    if senha == valor:
        print("Login efeituado com sucesso!")
        break
    else:
        tentativas += 1
        if tentativas < 3:
            print("Login inválido! Está acabando as tentativas!")
        else:
            print("Login inválido! Usuário bloqueado procure o suporte!")

#ATIVIDADE 5
for n in range(1, 31):
    mult3 = n % 3
    if mult3 == 0:
        continue
    print(n)
    if n == 25:
        break 

#ATIVIDADE 6
num = int(input("Digite um número: "))
n = 0
soma = 0

while num != 0:
    n += 1
    soma += num
    num = int(input("Digite um número: "))
if n > 0:
    media = (soma/n)
    print(f"Você digitou {n} números e a média deles equivale à {media}")
else:
    print("Opção inválida!")
