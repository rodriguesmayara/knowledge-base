print("Bem vindo (a) a partida de Marvel Champions!\n")

#01 - Preparando a mesa
#Dados do herói
hero = input ("Qual herói você será? ")
hero_life = int(input(f"Digite o valor da vida de {hero}: "))
hero_attack = int(input(f"Digite o valor do ataque de {hero}: "))
hero_defense = int(input(f"Digite o valor da defesa de {hero}: "))
hero_aspecto = float(input(f"Digite o valor decimal do aspecto de agressão de {hero}: "))

#Dados do vilão
villain = input ("Qual vilão você irá lutar? ")
villain_life = int(input(f"Digite o valor da vida de {villain}: "))
villain_attack = int(input(f"Digite o valor do ataque de {villain}: "))
villain_defense = int(input(f"Digite o valor da defesa de {villain}: "))
ameaca_atual = int(input(f"Digite o valor inicial da ameaça do plano de {villain}: "))
ameaca_limite = int(input(f"Digite o valor do limite de ameaça do plano de {villain}: "))

#Váriaveis de estado
hero_form = True
villain_atordoado = False
game_over = False

# Resumo da mesa
print("\n--- RESUMO DA MESA ---")
print(f"Herói: {hero} | Vida: {hero_life} | Ataque: {hero_attack} | Defesa: {hero_defense}")
print(f"Multiplicador de Agressão: {hero_aspecto} | Forma de herói: {hero_form}")
print(f"Vilão: {villain} | Vida: {villain_life} | Atordoado: {villain_atordoado}")
print(f"Ameaça do plano: {ameaca_atual}/{ameaca_limite}\n")

# 02 - Escolhendo a forma e 03 - O ataque do herói

hero_form_atual = input (f"{hero} agirá como herói ou alter-ego? ").strip().lower()

if hero_form_atual == "herói" or hero_form_atual == "heroi":
    print(f"{hero} irá atacar!")

    #Verificando se o modificador de agressão irá ser contabilizado
    carta_aspecto = int(input(f"A carta escolhida para o ataque é do tipo agressão? [1 - Sim] ou [2 - Não] "))
    if carta_aspecto == 1:
        hero_attack *= hero_aspecto
        print(f"O ataque de {hero} sofre alteração do modificador de agressão!")
        print(f"Valor atual: {hero_attack}!")
    elif carta_aspecto == 2:
        print(f"O ataque de {hero} não sofre alteração do modificador de agressão! ")
    else:
        print("Resposta inválida, o ataque não sofrerá modificações!")

    #Verificando o dano pela carta de ataque
    carta_valida = True
    carta_attack = int(input("Digite o valor da carta de ataque entre 1 e 3: "))
    if carta_attack == 1:
        print(f"O ataque de {hero} será {hero_attack}!")
    elif carta_attack == 2:
        hero_attack += 2
        print(f"O ataque de {hero} terá bônus de +2 se tornando: {hero_attack}!")
    elif carta_attack == 3:
        hero_attack *= 2
        print(f"O ataque de {hero} terá dobrado se tornando: {hero_attack}!")
    else:
        carta_valida = False
        print("Carta inválida")
        print(f"O ataque de {hero} será {hero_attack}!")

    #Calculando o dano
    villain_estado = int(input(f"{villain} está atordoado? [1 - Sim] ou [2 - Não] "))

    if carta_valida == True:
        print(f"Estado do {villain} registrado com sucesso!")
        if villain_estado == 1:
            villain_atordoado = True 
            villain_dano = ((hero_attack - villain_defense) + 2)
            print("Será contabilizado +2 de dano de bônus devido ao monstro estar atordoado!")
            if villain_dano <= 0:
                print(f"{villain} consegue se defender do ataque sem sofre dano!")
            else:
                print(f"{villain} recebe {villain_dano}!")
                villain_life -= villain_dano
                print(f"{villain} fica com {villain_life} pontos de vida!")
        else:
            print("Não será contabilizado bônus de dano pois o monstro não está atordoado!")
            villain_dano = (hero_attack - villain_defense)
            if villain_dano <= 0:
                print(f"{villain} consegue se defender do ataque sem sofre dano!")
            else:
                print(f"{villain} recebe {villain_dano}!")
                villain_life -= villain_dano
                print(f"{villain} fica com {villain_life} pontos de vida!")
    else:
        print("Carta inválida!")      
elif hero_form_atual == "alter-ego":
    hero_form = False
    print(f"{hero} pode remover ameaças do plano principal de {villain}!")
    ameaca_removida = int(input(f"Digite a quantidade de ameaça(s) removida (s) por {hero}: "))
    ameaca_atual -= ameaca_removida
    print(f"O valor da quantidade de ameaça atual é: {ameaca_atual}")
    if ameaca_atual <= 0:
        print(f"O plano de {villain} foi frustrado!")
    else:
        print(f"O plano de {villain} ainda está de pé!")
else:
    print(f"{hero} perdeu seu turno!")

# 04 - A reação do vilão
if villain_life > 0:
    print(f"Atualmente a vida de {villain} é {villain_life}, ele pode atacar!")
    if villain_atordoado == False:
        print(f"O {villain} irá atacar!")
        #VERIFICANDO REAÇÃO DO HERÓI
        hero_reacao = input(f"{hero} você irá se defender do ataque? [sim] ou [não]").lower()
        if hero_reacao == "sim":
            if hero_defense >= villain_attack:
                print(f"{hero} tem defesa maior ou igual que ataque de {villain}!")
                print(f"{hero} não recebe dano!")
            else:
                hero_dano = (villain_attack - hero_defense)
                hero_life -= hero_dano
                print(f"{hero} tem defesa menor que ataque de {villain}!")
                print(f"{hero} recebe {hero_dano} dano! Ficando com {hero_life} pontos de vida!")
        elif hero_reacao == "não" or hero_reacao == "nao":
            print(f"{hero} receberá todo o ataque de {villain}!")
            hero_life -= villain_attack
            print(f"{hero} recebe {villain_attack} dano! Ficando com {hero_life} pontos de vida!")
        else:
            hero_life -= (2*villain_attack)
            print(f"Opção inválida!{hero} recebeu o dobro do ataque de {villain}!")
            print(f"{hero}, restou {hero_life} pontos de vida!")               
        #VERIFICANDO STATUS DO HERÓI
        if hero_life <= 0:
            game_over = True
            print(f"{hero}, você foi de arrasta! Essa é sua quantidade de vida: {hero_life}!")
        elif hero_life > 0 and hero_life <= 5:
            print(f"{hero}, você está quase indo de arrasta! Te resta {hero_life} pontos de vida!")
        else:
            print(f"{hero}, você ainda tem tempo! Te resta {hero_life} pontos de vida!")
    else:
        print(f"O {villain} está atordoado, ele não consegue atacar!")
        villain_atordoado = False
        print(f"A partir de agora {villain} não está mais atordoado!")
else:
    print(f"Parabéns {hero}, você derrotou {villain}!")

# 05 - A ameaça avança, ou não!
if villain_life > 0 and game_over == False:
    ameaca_adicionada = int(input("Digite o valor do acelerador do plano: "))
    ameaca_atual += ameaca_adicionada
    if ameaca_atual >= ameaca_limite:
        print(f"{villain}, conseguiu concluir seu plano e venceu!")
        game_over = True
    elif (ameaca_limite - ameaca_atual) < 3 and (ameaca_limite - ameaca_atual) > 0:
        print(f"Alerta Máximo!!! {villain} está quase concluíndo seu plano!") 
    else:
        print(f"{hero}, você ainda pode impedir de {villain} terminar seu plano!")
else:
    print(f"{villain}, não avançou no plano!")

# 06 - Resultado final!
print("Análise Final")
if villain_life <= 0:
    print(f"{hero}, venceu! A vida de {villain} acabou!")
elif hero_life <= 0:
    print(f"{villain}, venceu! A vida de {hero} acabou!")
elif ameaca_atual >= ameaca_limite:
    print(f"Derrrota pois {villain} concluiu seu plano!")
else:
    print("O jogo continua!")

print("\n--- RESUMO FINAL ---")
print(f"{hero}: {hero_life} de vida | {villain}: {villain_life} de vida | Ameaça: {ameaca_atual}/{ameaca_limite}")