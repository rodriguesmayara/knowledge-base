protagonista = 120
print("Aqui está a quantidade de flechas do protagonista: " + str(protagonista) + " unidades.")

inimigo = 25
print("Aqui está a quantidade de vida do inimigo: " + str(inimigo) + " unidades.")

if inimigo > protagonista:
    print("O inimigo ficou com " + str(inimigo - protagonista) + " de vida. Infelizmente você morreu!" )
if inimigo <= protagonista:
    print("O inimigo morreu, meus parabéns! Você ficou com " + str(protagonista - inimigo) + " flechas para a próxima aventura!.")




"""Imagine que você está programando um jogo em que o protagonista pode atirar flechas. 
Se o protagonista tem flechas o suficiente para derrotar um inimigo, ele ganha o jogo, se não tem, ele perde.
Como ficaria o programa desse jogo?
Você pode escolher a quantidade de flechas e de pontos de vida do inimigo. Cada flecha tira um ponto de vida.
Use if, print e variável"""