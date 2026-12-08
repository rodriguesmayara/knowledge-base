class Jogo:
    """Representa um jogo genérico (board game ou RPG) no acervo."""

    catalogo = []

    def __init__(self, titulo, categoria, nota):
        self.titulo = titulo
        self.categoria = categoria
        self.nota = nota
        # Registra automaticamente cada novo jogo no acervo da classe
        Jogo.catalogo.append(self)

    @property
    def classificacao(self):
        # Converte a nota numérica em um selo rápido de recomendação
        if self.nota >= 9:
            return "Imperdível"
        if self.nota >= 7:
            return "Muito bom"
        return "Vale a mesa"

    def __str__(self):
        return f"{self.titulo} | Categoria: {self.categoria} | Nota: {self.nota:.1f} ({self.classificacao})"


class BoardGame(Jogo):
    """Subclasse para jogos de tabuleiro com faixa de jogadores."""

    def __init__(self, titulo, categoria, nota, jogadores):
        super().__init__(titulo, categoria, nota)
        self.jogadores = jogadores

    def __str__(self):
        return f"[Board Game] {super().__str__()} | Jogadores: {self.jogadores}"


class Rpg(Jogo):
    """Subclasse para RPGs de mesa com o sistema utilizado."""

    def __init__(self, titulo, categoria, nota, sistema):
        super().__init__(titulo, categoria, nota)
        self.sistema = sistema

    def __str__(self):
        return f"[RPG] {super().__str__()} | Sistema: {self.sistema}"