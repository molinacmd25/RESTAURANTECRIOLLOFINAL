import Pedido


class PedidoController:
    def __init__(self):
        self.pedidos = []

    def crear_pedido(self, id_pedido):
        pedido = Pedido(id_pedido)
        self.pedidos.append(pedido)
        return pedido