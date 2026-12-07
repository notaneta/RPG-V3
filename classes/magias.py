class Magias:
    def __init__(self, id, nome, dano, custo, requisito):
        self.id = id
        self.nome = nome
        self.dano = dano
        self.custo = custo
        self.requisito = requisito

    def mostrarmagias(self):
        print(f"Dano: {self.dano}")
        print(f"Custo MP: {self.custo}")
