from datetime import datetime

class Venta:
    def __init__(self,pedido,metodo_pago,tipo, mesa=None):
        self.pedido = pedido
        self.total = pedido.calcular_total()
        self.metodo_pago = metodo_pago
        self.tipo = tipo
        self.mesa = mesa
        self.fecha = datetime.now()

    def procesar_venta(self):
        for detalle in self.pedido.detalles:
            if not detalle.producto.reducir_stock(detalle.cantidad):
                return False
        return True

    def generar_comprobante(self, cliente):
        print("========================")
        print(f"   PEDIDO  # {str(self.pedido.id_pedido).zfill(4)}")
        print("========================")
        print(f"Cliente       : {cliente}")

        if self.mesa:
            print(f"Mesa          : {self.mesa.numero}")

        print(f"Método pago   : {self.metodo_pago}")
        print("Fecha         :", self.fecha.strftime("%d/%m/%Y %H:%M"))
        print(f"Tipo          : {self.tipo}\n")

        print("Platos:")
        for d in self.pedido.detalles:
            print(f"  - {d.producto.nombre} x{d.cantidad}: {d.calcular_subtotal():.2f} Bs")

        print("\nTOTAL: {:.2f} Bs".format(self.total))
        print("========================")