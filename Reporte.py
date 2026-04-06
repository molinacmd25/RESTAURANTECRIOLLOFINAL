class Reporte:
    def __init__(self):
        self.ventas = []

    def agregar_venta(self, venta):
        self.ventas.append(venta)
        
    def mostrar_ventas(self):
        print("\n=== VENTAS ===")
        for v in self.ventas:
            print(f"Venta total: Bs {v.total}")

    def productos_mas_vendidos(self):
        conteo = {}
        for v in self.ventas:
            for d in v.pedido.detalles:
                nombre = d.producto.nombre
                conteo[nombre] = conteo.get(nombre, 0) + d.cantidad

        print("\n=== MÁS VENDIDOS ===")
        for nombre, cantidad in conteo.items():
            print(f"{nombre}: {cantidad} vendidos")

    def total_ingresos(self):
        total = sum(v.total for v in self.ventas)
        print("\nIngresos totales: Bs", total)