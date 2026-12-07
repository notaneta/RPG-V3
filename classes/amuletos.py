from .cores import Cores


class Amuletos_Ataque:
    def __init__(self, nome, descricao, dano, custo):
        self.nome = nome
        self.descricao = descricao
        self.dano = dano
        self.custo = custo

    def mostrar_item(self, id_item=None, ouro_jogador=None):
        cor = ""
        reset = ""
        if ouro_jogador is not None:
            cor = Cores.VERDE if ouro_jogador >= self.custo else Cores.CINZA
            reset = Cores.RESET

        prefixo = f"[{id_item:>2}] " if id_item is not None else ""
        print(
            f"{cor}{prefixo}{self.nome:<22} +{self.dano:>2} ATK   {self.custo:>3} ouro{reset}"
        )
        print(f"      {self.descricao}")

    def comprar(self, heroi):
        heroi.ouro -= self.custo

    def equipar(self, heroi):
        heroi.ataque += self.dano

    def __str__(self):
        return self.nome


class Amuletos_Defesa:
    def __init__(self, nome, descricao, defesa, custo):
        self.nome = nome
        self.descricao = descricao
        self.defesa = defesa
        self.custo = custo

    def mostrar_item(self, id_item=None, ouro_jogador=None):
        cor = ""
        reset = ""
        if ouro_jogador is not None:
            cor = Cores.VERDE if ouro_jogador >= self.custo else Cores.CINZA
            reset = Cores.RESET

        prefixo = f"[{id_item:>2}] " if id_item is not None else ""
        print(
            f"{cor}{prefixo}{self.nome:<22} +{self.defesa:>2} DEF   {self.custo:>3} ouro{reset}"
        )
        print(f"      {self.descricao}")

    def comprar(self, heroi):
        heroi.ouro -= self.custo

    def equipar(self, heroi):
        heroi.defesa += self.defesa

    def __str__(self):
        return self.nome


class Amuletos_Mana:
    def __init__(self, nome, descricao, mana, custo):
        self.nome = nome
        self.descricao = descricao
        self.mana = mana
        self.custo = custo

    def mostrar_item(self, id_item=None, ouro_jogador=None):
        cor = ""
        reset = ""
        if ouro_jogador is not None:
            cor = Cores.VERDE if ouro_jogador >= self.custo else Cores.CINZA
            reset = Cores.RESET

        prefixo = f"[{id_item:>2}] " if id_item is not None else ""
        print(
            f"{cor}{prefixo}{self.nome:<22} +{self.mana:>2} MP   {self.custo:>3} ouro{reset}"
        )
        print(f"      {self.descricao}")

    def comprar(self, heroi):
        heroi.ouro -= self.custo

    def equipar(self, heroi):
        heroi.manamax += self.mana

    def __str__(self):
        return self.nome
