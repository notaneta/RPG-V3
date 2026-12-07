import random

from .monstro import Monstro


class Boss(Monstro):  # EXCLUSIVO DOS BOSSES POR HORA , defesa magica e defesa(ataque)
    def __init__(self, nome, vida, ataque, ouro, xp, habilidade, defesa):
        super().__init__(nome, vida, ataque, ouro, xp)
        self.habilidade = habilidade
        self.defesa = defesa
        self.defesa_magica = 0
        self.habilidade_usada = False
        self.skill_stun = False

    def mostrar_status(self):
        print("============ INIMIGO ============")
        print(f"Nome: {self.nome}")
        print(f"Vida: {self.vida}/{self.vidamax}")
        print(f"Ataque: {self.ataque}")

    def atacar_calculo(self, heroi, defendendo=False, gera_furia=True):
        ataquefinal = max(1, self.ataque - heroi.defesa)
        if defendendo:
            ataquefinal = max(1, ataquefinal // 2)  # "dano pela metade"
        heroi.vida -= ataquefinal
        if gera_furia:
            heroi.foco = min(
                100, heroi.foco + random.randint(3, 6) + heroi.focogen * 0.07
            )
        return ataquefinal

    def usar_habilidade(self, heroi):
        mensagens = []
        for habilidade in self.habilidade:
            mensagens += habilidade(heroi, self)
        return mensagens
