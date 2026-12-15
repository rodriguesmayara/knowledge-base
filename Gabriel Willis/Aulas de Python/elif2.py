"""Crie um programa que recebe 3 notas de um aluno, calcula a média dessas provas,
e então utiliza comandos condicionais encadeados para jogar na tela se o aluno foi Reprovado (média menor que 5), Aprovado ou se ele teve a Nota Perfeita (tirou nota 10 três vezes)."""

nota1 = float(input("Digite a nota: "))
if nota1 < 0:
    nota1 = 0
    print("Nota negativa inválida! Nota considerada 0")
elif nota1 > 10:
    nota1 = 10
    print("Nota maior que 10 inválida! Nota considerada 10")

nota2 = float(input("Digite a nota: "))
if nota2 < 0:
    nota2 = 0
    print("Nota negativa inválida! Nota considerada 0")
elif nota2 > 10:
    nota2 = 10
    print("Nota maior que 10 inválida! Nota considerada 10")

nota3 = float(input("Digite a nota: "))
if nota3 < 0:
    nota3 = 0
    print("Nota negativa inválida! Nota considerada 0")
elif nota3 > 10:
    nota3 = 10
    print("Nota maior que 10 inválida! Nota considerada 10")

media = (nota1 + nota2 + nota3)/3


if media < 5:
    print(f"Reprovado! Média: {media:.2f} nota F")
elif media < 6:
    print(f"Aprovado! Média: {media:.2f} nota F")
elif media < 7:
    print(f"Aprovado! Média: {media:.2f} nota D")
elif media < 8:
    print(f"Aprovado! Média: {media:.2f} nota C")
elif media < 9:
    print(f"Aprovado! Média: {media:.2f} nota B")
elif media < 10:
    print(f"Aprovado! Média: {media:.2f} nota A")
else:
    print(f"Nota Perfeita! Média: {media:.2f} nota A")

"""A (9 a 10)
B (8 a 8.9)
C (7 a 7.9)
D (6 a 6.9)
F (Menor que 6)"""