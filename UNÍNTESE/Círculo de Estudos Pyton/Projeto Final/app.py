# Tema: Acervo de Board Games e RPGs
# Onde está cada item exigido:
# - Import: linha 10 (from modelos import Jogo, BoardGame, Rpg)
# - Classe mãe: arquivo modelos.py, classe Jogo (com __init__ na linha 6)
# - Classe filha: arquivo modelos.py, classes BoardGame e Rpg (com super() nas linhas 27 e 37)
# - Decorator: arquivo modelos.py, @property na linha 13 (classificacao)
# - Funções com def: arquivo app.py (ler_inteiro, ler_nota, cadastrar_boardgame, cadastrar_rpg, listar_catalogo, exibir_menu)
# - Menu recursivo: arquivo app.py, função exibir_menu()

from modelos import Jogo, BoardGame, Rpg


def ler_inteiro(mensagem):
    # Garante que o programa não quebre se o usuário digitar texto em vez de número
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")


def ler_nota(mensagem):
    # Valida número decimal e mantém a nota dentro da faixa de 0 a 10
    while True:
        try:
            nota = float(input(mensagem))
            if 0 <= nota <= 10:
                return nota
            print("A nota precisa estar entre 0 e 10.")
        except ValueError:
            print("Digite uma nota numérica válida (ex: 9.0).")


def cadastrar_boardgame():
    titulo = input("Nome do Board Game: ")
    categoria = input("Categoria/Mecânica: ")
    nota = ler_nota("Nota (0 a 10): ")
    jogadores = input("Número de jogadores (ex: 1 a 4): ")
    BoardGame(titulo, categoria, nota, jogadores)
    print(f"Board Game '{titulo}' cadastrado com sucesso!\n")


def cadastrar_rpg():
    titulo = input("Nome do RPG: ")
    categoria = input("Temática/Gênero: ")
    nota = ler_nota("Nota (0 a 10): ")
    sistema = input("Sistema (ex: D&D 5e, Solo): ")
    Rpg(titulo, categoria, nota, sistema)
    print(f"RPG '{titulo}' cadastrado com sucesso!\n")


def listar_catalogo():
    print("\n--- Acervo de Board Games e RPGs ---")
    for indice, jogo in enumerate(Jogo.catalogo, start=1):
        print(f"{indice}. {jogo}")
    print()


def exibir_menu():
    print("=== ACERVO DE BOARD GAMES & RPG ===")
    print("[1] Cadastrar Board Game")
    print("[2] Cadastrar RPG")
    print("[3] Listar Acervo")
    print("[4] Sair")

    opcao = ler_inteiro("Escolha uma opção: ")

    match opcao:
        case 1:
            cadastrar_boardgame()
            exibir_menu()
        case 2:
            cadastrar_rpg()
            exibir_menu()
        case 3:
            listar_catalogo()
            exibir_menu()
        case 4:
            print("Encerrando o acervo. Boa jogatina!")
        case _:
            print("Opção inválida.\n")
            exibir_menu()


# Jogos iniciais do acervo da usuária
BoardGame("Zombicide", "Cooperativo / Miniaturas", 9.7, "1 a 6")
BoardGame("Dixit", "Party / Dedução Criativa", 6.0, "3 a 8")
BoardGame("Azul", "Abstrato / Alocação de Peças", 9.0, "2 a 4")
BoardGame("Marvel Champions", "Card Game Cooperativo", 10.0, "1 a 4")
BoardGame("Bandido", "Card Game Cooperativo", 7.0, "1 a 4")
BoardGame("Ticket to Ride", "Estratégia / Construção de Rotas", 8.0, "2 a 5")
BoardGame("Gloomhaven: Presas do Leão", "Dungeon Crawler / Campanha", 9.0, "1 a 4")
Rpg("Dungeons & Dragons 5e", "Fantasia Medieval", 9.6, "d20")
Rpg("Four Against Darkness", "Dungeon Crawler Solo", 8.5, "Solo / 2d6")
Rpg("3DeT Victory", "Aventura / Anime", 8.0, "3DeT")

exibir_menu()