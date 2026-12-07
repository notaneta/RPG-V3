import random


class Monstro:
    def __init__(self, nome, vida, ataque, ouro, xp):

        self.nome = nome
        self.vida = vida
        self.vidamax = vida
        self.ataque = ataque
        self.ouro = ouro
        self.xp = xp
        self.skill_stun = False

    def mostrar_status(self):
        print(f"============ INIMIGO ============")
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
