
class DetallePedido:
    def __init__(self, producto, cantidad):
        self.cantidad = cantidad
        self.producto = producto
        
    def calcular_subtotal(self):
        return self.producto.precio * self.cantidad
    