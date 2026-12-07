import copy
import random

from classes.cores import Cores
from combate import combateini, combatesys
from lore import boss_final_dialogo, dialogo_FINAL_verdadeiro
from util import limpar_tela


class Progressao:

    def __init__(self, nome, lista_inimigos, boss, proximo_cenario):
        self.nome = nome
        self.lista_inimigos = lista_inimigos
        self.boss = boss
        self.bossderrotado = False
        self.progresso = 0
        self.lutas_para_boss = 5
        self.boss_especial_derrotado = False
        self.proximo_cenario = proximo_cenario

    def __eq__(self, outro):
        if not isinstance(outro, Progressao):
            return NotImplemented
        return self.nome == outro.nome

    def __hash__(self):
        return hash(self.nome)

    def chamarboss(
        self, heroi, zona4_castelo_do_caos, dialogo2_boss=False, final_verdadeiro=False
    ) -> bool:
        if not self.bossderrotado and self.progresso >= self.lutas_para_boss:
            inimigo = copy.deepcopy(self.boss[0])
            inimigo.nome = f"{Cores.VERMELHO}{inimigo.nome}{Cores.RESET}"
            if self == zona4_castelo_do_caos:
                boss_final_dialogo(heroi, inimigo)

            combatesys(heroi, inimigo)

            if final_verdadeiro and dialogo2_boss:
                dialogo_FINAL_verdadeiro(heroi, inimigo)
                return True
        return False

    def chamar_boss_especial(self, heroi, zona4_castelo_do_caos):
        if heroi.zona_atual == zona4_castelo_do_caos:
            from eventos import evento_raid_vila_destruida

            evento_raid_vila_destruida(heroi)
            limpar_tela()
            heroi.focogen += 0.1
            print(
                "Parabéns! Você venceu a luta e sua geração de Fúria aumentou em +0.5\n"
            )
            heroi.vida = heroi.vidamax
            heroi.mana = heroi.manamax
            print("Seu HP e MP foram restaurados!\n")
            input("Pressione ENTER para continuar...")

            return

        inimigo = copy.deepcopy(self.boss[1])
        inimigo.nome = f"{Cores.VERMELHO}{inimigo.nome}{Cores.RESET}"
        combatesys(heroi, inimigo)
        if inimigo.vida <= 0:
            limpar_tela()
            heroi.focogen += 0.3
            print(
                "Parabéns! Você venceu a luta e sua geração de Fúria aumentou em +0.5"
            )
            input("Pressione ENTER para continuar...")

            return

    def avançarjogo(self):
        self.progresso += 1

    def explorar(self, heroi):
        inimigoaleatório = copy.deepcopy(random.choice(self.lista_inimigos))
        combateini(heroi, inimigoaleatório)
        return
