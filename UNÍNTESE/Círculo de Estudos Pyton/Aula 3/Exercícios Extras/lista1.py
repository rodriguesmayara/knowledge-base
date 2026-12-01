#ATIVIDADE 1
nomes = [ "Mayara", "Gabriela"," Bianca", "Marcelo", "Giovana" ]
print(nomes [0])
print(nomes[-1])
print(nomes [1:-1])

#ATIVIDADE 2
caps = [ "Mayara", "Gabriela"," Bianca", "Marcelo", "Giovana" ]
caps.append("Graziele")
caps.remove("Gabriela")
print(caps)

#ATIVIDADE 3
print(caps[::-1])

#ATIVIDADE 4
numeros = [21, 7, 11, 564, 28, 97]
maior = max(numeros)
menor = min(numeros)
soma = sum(numeros)
print(soma)
print(maior)
print(menor)

#ATIVIDADE 5
pessoa = {"nome": "Mayara", "idade": 28, "profissão" : "enfermeira"}
print(pessoa)
pessoa["idade"] = 15
pessoa["cidade"] = "osasco"

for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

#ATIVIDADE 6
sala = [{"nome": "Mayara", "nota": 8.9}, {"nome": "Júlio", "nota": 7.9}, {"nome": "Rafael", "nota": 9.7}]

melhor = sala[0]
for aluno in sala:
    if aluno["nota"] > melhor ["nota"]:
        melhor = aluno 
print(melhor["nome"])
print(melhor["nota"])