from DetallePedido import DetallePedido


class Pedido:
    def __init__(self, id_pedido):
        self.id_pedido = id_pedido
        self.detalles = []

    def agregar_producto(self, producto, cantidad):
        detalle = DetallePedido(producto, cantidad)
        self.detalles.append(detalle)

    def calcular_total(self):
        return sum(d.calcular_subtotal() for d in self.detalles)

    def mostrar_detalle(self):
        print("===TU PEDIDO ===")
        for d in self.detalles:
            
            print(f"{d.producto.nombre} | {d.cantidad} | Bs {d.calcular_subtotal()}")
    