class Mesa:
    def __init__(self, numero):
        self.numero = numero
        self.ocupada = False

    def ocupar(self):
        self.ocupada = True

    def liberar(self):
        self.ocupada = False