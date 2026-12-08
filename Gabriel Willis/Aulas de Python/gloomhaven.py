print("Bem vindo (a)! Começa agora uma missão em Gloomhaven: Jaws of the Lion\n")

print("Missão 1: Montando a mesa - Selecionando os personagens")
hero = int(input("Escolha um herói entre: [1] Red Guard, [2] Hatchet, [3] Voidwarden ou [4] Demolitionist\n"))

#VÁRIÁVEIS DO HERÓI
hero_xp = 0
hero_ouro =0

#ESCOLHA DO HERÓI
if hero == 1:
    print("Red Guard foi escolhido!")
    vida_hero = 10
    ataque_hero = 2
    bonus_hero = 1.5
    iniciativa_hero = int(input("Digite o valor da iniciativa na carta!\n"))
    print(f"Dados do Herói Selecionado: Vida - {vida_hero} Ataque - {ataque_hero} Bônus - {bonus_hero} Iniciativa Inicial - {iniciativa_hero} XP Inicial - {hero_xp} Ouro Inicial - {hero_ouro} \n")
elif hero == 2:
    print("Hatchet foi escolhido!")
    vida_hero = 8
    ataque_hero = 2
    bonus_hero = 1.5
    iniciativa_hero = int(input("Digite o valor da iniciativa na carta!\n"))
    print(f"Dados do Herói Selecionado: Vida - {vida_hero} Ataque - {ataque_hero} Bônus - {bonus_hero} Iniciativa Inicial - {iniciativa_hero} XP Inicial - {hero_xp} Ouro Inicial - {hero_ouro} \n")
elif hero == 3:
    print("Voidwarden foi escolhido!")
    vida_hero = 6
    ataque_hero = 3
    bonus_hero = 1.5
    iniciativa_hero = int(input("Digite o valor da iniciativa na carta!\n"))
    print(f"Dados do Herói Selecionado: Vida - {vida_hero} Ataque - {ataque_hero} Bônus - {bonus_hero} Iniciativa Inicial - {iniciativa_hero} XP Inicial - {hero_xp} Ouro Inicial - {hero_ouro} \n")
elif hero == 4:
    print("Demolitionist foi escolhido!")
    vida_hero = 8
    ataque_hero = 3
    bonus_hero = 1.5
    iniciativa_hero = int(input("Digite o valor da iniciativa na carta!\n"))
    print(f"Dados do Herói Selecionado: Vida - {vida_hero} Ataque - {ataque_hero} Bônus - {bonus_hero} Iniciativa Inicial - {iniciativa_hero} XP Inicial - {hero_xp} Ouro Inicial - {hero_ouro} \n")
else:
    print("Herói Bloqueado tente novamente em outra oportunidade! - Escolhido Voidwarden por padrão!")
    vida_hero = 6
    ataque_hero = 3
    bonus_hero = 1.5
    iniciativa_hero = int(input("Digite o valor da iniciativa na carta!\n"))
    print(f"Dados do Herói Selecionado: Vida - {vida_hero} Ataque - {ataque_hero} Bônus - {bonus_hero} Iniciativa Inicial - {iniciativa_hero} XP Inicial - {hero_xp} Ouro Inicial - {hero_ouro} \n")

#ESCOLHA DO MONSTRO
monster = int (input("Escolha um monstro entre: [1] Bandit Guard ou [2] Living Bones\n"))

if monster == 1:
    print("Bandit Guard foi escolhido!")
    vida_monster = 6
    ataque_monster = 2
    bonus_monster = 1.5
    iniciativa_monster = 50
    print(f"Dados do Monstro Selecionado: Vida - {vida_monster} Ataque - {ataque_monster} Bônus - {bonus_monster} Iniciativa Inicial - {iniciativa_monster} \n")
elif monster == 2:
    print("Living Bones foi escolhido!")
    vida_monster = 9
    ataque_monster = 3
    bonus_monster = 1.5
    iniciativa_monster = 30
    print(f"Dados do Monstro Selecionado: Vida - {vida_monster} Ataque - {ataque_monster} Bônus - {bonus_monster} Iniciativa Inicial - {iniciativa_monster} \n")
else:
    print("Monstro Bloqueado tente novamente em outra oportunidade! - Escolhido Living Bones por padrão!")
    vida_monster = 9
    ataque_monster = 3
    bonus_monster = 1.5
    iniciativa_monster = 30
    print(f"Dados do Monstro Selecionado: Vida - {vida_monster} Ataque - {ataque_monster} Bônus - {bonus_monster} Iniciativa Inicial - {iniciativa_monster} \n")

#VÁRIÁVEIS DE ESTADO
hero_vivo = True
monster_vivo = True
porta_aberta = False

print("Missão 2 Quem age primeiro? - Preparado para o primeiro combate?")

#ORDEM DE TURNO
if iniciativa_hero < iniciativa_monster:
    print(f"A iniciativa do herói {iniciativa_hero} é menor que a do monstro {iniciativa_monster}!")
    print("Herói irá começar o combate!\n")
elif iniciativa_hero > iniciativa_monster:
    print(f"A iniciativa do herói {iniciativa_hero} é maior que a do monstro {iniciativa_monster}!")
    print("Monstro irá começar o combate!\n")
else:
    print(f"A iniciativa do herói e monstro são iguais {iniciativa_hero}, pelas regras nesses casos o herói tem vantagem!")
    print("Herói irá começar o combate!\n")

print("Missão 3 O baralho de modificadores - Será que esse ataque vai rolar mesmo?")

#MODIFICADOR DE ATAQUE
mod = int (input("Digite o valor da carta de modificador selecionada: [1] a [6]\n"))
miss = False 

if mod == 1:
    print("Miss, você errou o seu ataque!\n")
    miss = True
elif mod == 2:
    print("Você atacou mas perdeu -1 no seu ataque!\n")
    ataque_hero -= 1
elif mod == 3 or mod == 4:
    print("O seu ataque não sofreu modificações!\n")
elif mod == 5:
    print("Você atacou e ganhou +1 no seu ataque!\n")
    ataque_hero += 1
elif mod == 6:
    print("Crítico, você atacou e dobrou o seu ataque!\n")
    ataque_hero *= 2
else:
    print("Valor inválido! Você se atrapalhou no ataque — considerado Miss!\n")
    miss = True

print("Missão 4 Resolvendo o ataque - Hora do combate!")

#PARAMETRO DE ATAQUE DE MONSTRO
monstro_atacou = False

#BATALHA
if iniciativa_hero <= iniciativa_monster:
    print("A batalha está começando!")
    if miss == True:
        print("O seu ataque falhou!\n")
        print(f"Vida do monstro: {vida_monster}\n")
    else:
        forte_hero = input("O Herói está forte? [S] ou [N]")

        #VALIDAÇÃO FORÇA DO HERÓI
        if forte_hero == "S" or forte_hero == "N":
            print("Infromação salva")
        else:
            forte_hero = "N"
            print("Valor inválido, monstro considerado forte!")

        #VALIDAÇÃO COM MODIFICADORES
        if forte_hero == "S":
            dano_no_monster = ataque_hero * bonus_hero
            print(f"Tipo do dano (com bônus): {type(dano_no_monster)}")
        else:
            dano_no_monster = ataque_hero
        vida_monster -= dano_no_monster
        print(f"Dano causado: {dano_no_monster} | Vida do monstro: {vida_monster}\n")
else:
    print("A batalha está começando!")
    monstro_atacou = True
    forte_monster = input("O Monstro está forte? [S] ou [N]\n")

    if forte_monster == "N":
        vida_hero -= ataque_monster
        print(f"Vida do herói: {vida_hero}")
    elif forte_monster == "S":
        vida_hero -= (ataque_monster)*(bonus_monster)
        print(f"Vida do herói: {vida_hero}")
    else:
        print("Erro de digitação, o monstro foi considerado forte!")
        vida_hero -= (ataque_monster)*(bonus_monster)
        print(f"Vida do herói: {vida_hero}")

    if vida_hero <= 0:
        hero_vivo = False
        print("O heroi caiu, antes mesmo de contra-atacar!")
    else:
        if miss == True:
                print("O seu ataque falhou!\n")
                print(f"Vida do monstro: {vida_monster}\n")
        else:
            forte_hero = input("O Herói está forte? [S] ou [N]\n")

            #VALIDAÇÃO FORÇA DO HERÓI
            if forte_hero == "S" or forte_hero == "N":
                print("Informação salva")
            else:
                forte_hero = "S"
                print("Valor inválido, herói considerado forte!")

            #VALIDAÇÃO COM MODIFICADORES
            if forte_hero == "S":
                dano_no_monster = ataque_hero * bonus_hero
                print(f"Tipo do dano (com bônus): {type(dano_no_monster)}")
            else:
                dano_no_monster = ataque_hero
            vida_monster -= dano_no_monster
            print(f"Dano causado: {dano_no_monster} | Vida do monstro: {vida_monster}\n")
print("Missão 5 Verificando se o monstro caiu - O monstro eu não sei, agora eu!")
#CONFERÊNCIA DO STATUS DO MONSTRO
if vida_monster <= 0:
    monster_vivo = False
    print("O monstro foi derrotado!\n")
elif vida_monster <= 3:
    print("O monstro está quase caindo!\n")
else:
    print("O monstro segue de pé e ameaçador!\n")
print("Missão 6 Recompensas - Vamos ver quanto rendeu essa brincadeirinha?!")
#CONFERÊNCIA DE RECOMPENSA
if monster_vivo == False:
    hero_ouro_encontrado = float(input("Qual a quantidade de ouro que o herói encontrou?\n"))
    hero_ouro += hero_ouro_encontrado
    if hero_ouro >= 100:
        print("Você pode comprar uma espada ao chegar na cidade!")
    else:
        print("Continue juntando seu dinheiro!!!")
    hero_xp += 5
    porta_aberta = True
    print(f"O monstro foi derrotado, você tem {hero_ouro} em sua conta, sua experiência é {hero_xp} xp e agora a porta está aberta!!!")
elif monstro_atacou == False and hero_vivo == True:
    vida_hero -= ataque_monster
    print(f"O monstro ataca! Vida atual do herói {vida_hero}!")
    if vida_hero <= 0:
        hero_vivo = False
    else:
        print("Apesar dos apesares, seguimos!")
print("Missão 7 Resultado do cenário - Bora ver o resultado final!")
#COMO TÁ O HERÓI
if hero_vivo == True and porta_aberta == True:
    print("Parabéns, o cenário foi concluído com sucesso!")
elif hero_vivo == False:
    print("Game over, amigo (a)! Seu herói morreu!")
else:
    print("Continue o combate no próximo round!")
print(f"\nResumo final do herói — Vida: {vida_hero} | XP: {hero_xp} | Ouro: {hero_ouro}")
  

    


