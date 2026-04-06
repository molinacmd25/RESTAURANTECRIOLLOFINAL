import Venta


class VentaController:
    def __init__(self):
        self.ventas = []

    def generar_venta(self, pedido):
        venta = Venta(pedido)
        if venta.procesar_venta():
            self.ventas.append(venta)
            return venta
        return None