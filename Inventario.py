class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def buscar_producto(self, codigo):
        for p in self.productos:
            if p.codigo == codigo:
                return p
        return None

    def mostrar_productos(self):
        for p in self.productos:
            print(p)
            
    def mostrar_por_categoria(self):
        categorias = {}

        for p in self.productos:
            if p.categoria not in categorias:
                categorias[p.categoria] = []

            categorias[p.categoria].append(p)  

        for categoria, lista in categorias.items():
            print(f"\n=== {categoria.upper()} ===")
            for p in lista: 
                print(f"{p.codigo} - {p.nombre} | Bs {p.precio} | Stock: {p.stock}")
                
    def alerta_stock_bajo(self, limite=5):
        print("\n Productos con stock bajo:")

        for p in self.productos:
            if p.stock <= limite:
                print(f"{p.nombre} | Stock: {p.stock}")