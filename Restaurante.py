class Restaurante:
    def __init__(self):
        self.mesas = []

    def agregar_mesa(self, mesa):
        self.mesas.append(mesa)

    def mostrar_mesas(self):
        print("\n=== MESAS ===")
        for m in self.mesas:
            estado = "Ocupada" if m.ocupada else "Libre"
            print(f"Mesa {m.numero} - {estado}")

    def buscar_mesa(self, numero):
        for m in self.mesas:
            if m.numero == numero:
                return m
        return None