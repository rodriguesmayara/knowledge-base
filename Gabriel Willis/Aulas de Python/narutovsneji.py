print("Bem vindo (a) ao simulador da luta Naruto vs Neji!\n")
print("Será que você consegue chegar ao fim desse desafio?\n")


print("Missão 1 - Dados dos Lutadores")

#Variáveis que guardam as informações dos lutadores!
#NARUTO
lutador1 = "Naruto"            
vida1 = 70
chakra1 = 151
forca1 = 1.5
depe1 = True

#NEJI
lutador2 = "Neji"
vida2 = 100
chakra2 = 100
forca2 = 2.5
depe2 = True

#Apresentação da luta
print(f"Naruto VS Neji\nOponente Uzumaki: {lutador1}, {vida1} pontos de vida e {chakra1} de chakra!\nOponente Hyūga: {lutador2}, {vida2} pontos de vida e {chakra2} de chakra!\n")

print("Missão 2 - Neji ataca")
print("Neji ataca com punho gentil, que de gentil é só o nome, nos pontos de chakra do Naruto que altera sua vida e diminui o chakra de Neji!")

#Golpe
golpe_punhogentil = 50
vida1 -= golpe_punhogentil

#Gasto de Chakra
gasto_punhogentil = 30
chakra2 -= gasto_punhogentil

print(f"Naruto: {vida1} (vida) | {chakra1} (chakra) \nNeji: {vida2} (vida) | {chakra2} (chakra)\n")

print("Missão 3 - Naruto reage ao massacre porque esse é o jeito ninja dele!")
print("Naruto para tentar passar pelo escudo do Byakugan usará o golpe que te reprovava, o multi clones da sombras. Tajuu Kage Bunshin no Jutsu para os íntimos!")

#Golpe
golpe_multiclones = 65
vida2 -= golpe_multiclones

#Gasto de Chakra
gasto_multiclones = 50
chakra1 -= gasto_multiclones

#Potência do Golpe (Float)
potencia_multiclones = golpe_multiclones * forca1
print(f"Esse golpe é potente pois são clones verdadeiros com chakra e não só sombras, a potência dele é o valor do dano multiplicado pela força do personagem no caso de naruto isso gera um valor {type (potencia_multiclones)} de {potencia_multiclones} pontos de potência!")

print(f"Naruto: {vida1} (vida) | {chakra1} (chakra) \nNeji: {vida2} (vida) | {chakra2} (chakra)\n")

print("Missão 4 - Momentos de Tensão entre os brothers")

#Verificação da vida do Naruto
if vida1 <= 50:
    print(f"Naruto está em perigo com {vida1} pontos de vida, cadê o seu jeito ninjaaaa?")
else:
    print(f"Naruto apresenta {vida1} pontos de vida, dá para o gasto!")

#Verificação da vantagem de chakra
if chakra1 > chakra2:
    print(f"Naruto está em vantagem em relação a quantidade de chakra com {chakra1} pontos de chakra")
else:
    print(f"Neji está em vantagem em relação a quantidade de chakra com {chakra2} pontos de chakra")

#Verificação se alguém já foi de arrasta
#Naruto
if vida1 <= 0:
    depe1 = False
    print(f"Naruto está no chão!")
else:
    print(f"Naruto está de pé")

#Neji
if vida2 <= 0:
    depe2 = False
    print(f"Neji está no chão!")
else:
    print(f"Neji está de pé")

#Verificação de empate
if vida1 == vida2:
    print(f"Naruto e Neji estão empatados com a mesma quantidade de vida, {vida1} pontos!")
else:
    print(f"Não temos empate parciais!\n")

print("Missão 5 - Momento do anime que Neji entende porque a obra se chama Naruto!")
print("Naruto desperta o chakra da Kyuubi! Isso faz com que o seu Chakra duplique! Deus abençõe Neji que já está ofegante!")

#Chakra final de Naruto 
chakra1 += chakra1
print(f" A quantidade de chakra atual de Naruto é de {chakra1}!")

#Golpe Final do Naruto
if chakra1 >= 200:
    vida2 -= 80
    print(f"Naruto consegue dar o golpe final! Neji está com {vida2} pontos de vida (ou de morte)!\n")
else:
    vida2 -= 40
    print(f"Naruto consegue dar um trabalho para Neji mas a luta continua!\n")

#Estado atual do Neji
if vida2 <= 0:
    depe2 = False
else:
    depe2 = True

print("Missão 6 - Hora da verdade!")
#Alguém caiu?
#Neji
if depe2 == False:
    print("Naruto venceu, the best!")
else:
    print("Neji ainda está de pé!")
#Naruto
if depe1 == False:
    print("Neji venceu (não dá pra ganhar todas né!)")
else:
    print("Naruto ainda está de pé, até parece que ia se abalar!")
#Ninguém 
if depe1 == True and depe2 == True:
    print("A luta continua! Até o próximo round!")

print("Eu não volto atrás na minha palavra. Esse é o meu jeito ninja! - Uzumaki, Naruto")