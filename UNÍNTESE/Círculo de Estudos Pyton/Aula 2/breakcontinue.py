while True:
    teste = int(input("Diga um número maior que 5000 para encerrar: "))
    if teste > 5000:
        break

for n in range(1, 6):
    if n == 3:
        continue
    print(n)