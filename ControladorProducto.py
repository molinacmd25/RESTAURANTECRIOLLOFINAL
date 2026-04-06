import Producto


class ProductoController:
    def __init__(self, inventario):
        self.inventario = inventario

    def crear_producto(self, codigo, nombre, precio, categoria, stock):
        producto = Producto(codigo, nombre, precio, categoria, stock)
        self.inventario.agregar_producto(producto)