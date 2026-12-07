from .cores import Cores


class Pocao:
    def __init__(self, id, nome, cura, custo, quantidade, descricao, tipo="vida"):
        self.id = id
        self.nome = nome
        self.cura = cura
        self.custo = custo
        self.quantidade = quantidade
        self.descricao = descricao
        self.tipo = tipo  # "vida", "mana" ou "revive"

    def mostrar_item(self, id_item=None, ouro_jogador=None):
        # Cores
        cor = ""
        reset = ""
        if ouro_jogador is not None:
            cor = Cores.VERDE if ouro_jogador >= self.custo else Cores.CINZA
            reset = Cores.RESET

        # Efeito formatado conforme o tipo
        if self.tipo == "vida":
            efeito = f"+{self.cura:>3} HP"
        elif self.tipo == "mana":
            efeito = f"+{self.cura:>3} MP"
        else:  # revive
            efeito = " revive "

        prefixo = f"[{id_item:>2}] " if id_item is not None else ""
        print(
            f"{cor}{prefixo}{self.nome:<20} {efeito:<9} -- {self.custo:>3} ouro{reset}"
        )
        # Descrição só quando é item especial (revive)
        if self.tipo == "revive":
            print(f"      {self.descricao}")
