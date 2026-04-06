
class Producto:
    def __init__(self, codigo, nombre, precio, categoria, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.stock = stock
    
    def actualizar_stock(self, cantidad):
        self.stock += cantidad

    def reducir_stock(self, cantidad):
        if self.stock >= cantidad:
            self.stock -= cantidad
            return True
        return False

    def __str__(self):
        return f"{self.codigo} - {self.nombre} | Bs {self.precio} | Stock: {self.stock} | Categoria: {self.categoria}"
    
    