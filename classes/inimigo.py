from .monstro import Monstro


class Inimigo(Monstro):
    def __init__(self, nome, vida, ataque, ouro, xp):
        super().__init__(
            nome, vida, ataque, ouro, xp
        )  # Herdou os parametros de monstro
        self.defesa = 0
        self.defesa_magica = 0
        self.habilidade = None

    def usar_habilidade(self, heroi):
        return []
