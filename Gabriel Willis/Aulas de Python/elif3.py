""""Vamos desenvolver um sistema para avaliar candidatos para uma vaga de emprego. 

O candidato só será contratado se:
Tem mais de 18 anos e
Tem experiência na área e
Não possui antecedentes criminais

Se o candidato não tem experiência, mas tem pelo menos ensino superior completo ou foi indicado por alguém da empresa e não tem antecedentes então será chamado para uma entrevista.

Em todos os outros casos, o candidato será rejeitado.
Dica: Use variáveis, input, print, int, if, elif, else, and, or, not e símbolos"""

idade = int(input("Digite a sua idade: "))
experiencia = input("Você tem experiência na área? [S] [N]")
crimes = input("Você tem antecedentes criminais? [S] [N]")
ensino = input("Você tem ensino superior completo? [S] [N]")
qi = input("Você foi indicado por alguem? [S] [N]")

if idade > 18 and experiencia == "S" and crimes == "N":
    print("Parabéns, você foi contratado!!!")
elif experiencia == "N" and (ensino == "S" or qi == "S") and crimes == "N":
    print("Qual a sua disponibilidade para uma entrevista?")
    disponibilidade = int(input("Segunda [1] - Quarta [2] - Quinta [3]"))
else:
    print("Você está no banco de talentos!")
