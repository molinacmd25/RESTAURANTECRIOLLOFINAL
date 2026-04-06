
from Mesa import Mesa
from Pedido import Pedido
from Producto import Producto
from Inventario import Inventario
from Restaurante import Restaurante
from Venta import Venta
from Reporte import Reporte
from datetime import date

def modo_cliente(inventario, reporte,restaurante):
        pedido = Pedido(1)
        print("====== MENÚ ======")
        inventario.mostrar_por_categoria()

        while True:
            print("\n1. Hacer pedido")
            print("2. Ver pedido")
            print("3. Confimar pedido")
            print("0. Salir")
        
            opcion = input("Seleccione: ")
            print("")

            if opcion == "1":
                while True:
                    codigo = input("Ingrese código del producto: ")

                    if codigo == "0":
                        break

                    producto = inventario.buscar_producto(codigo)

                    if producto:
                        cantidad = int(input("Cantidad: "))
                        
                        if producto.stock <= 5:
                            print("Stock bajo de este producto")

                        if producto.stock < cantidad:
                            print("No hay suficiente stock")
                        else:
                            pedido.agregar_producto(producto, cantidad)
                        print("Agregado al pedido")
                    else:
                        print("Producto no existe")
                        
            elif opcion == "2":
                pedido.mostrar_detalle()
                print("Total:", pedido.calcular_total())
                
            elif opcion == "3":
                if len(pedido.detalles) == 0:
                    print("No hay productos en el pedido")
                    continue
                
                print("Tipo de pedido:")
                print("1. En local")
                print("2. Para llevar")
                op_tipo = input("Seleccione: ")

                if op_tipo == "1":
                    tipo = "EN_LOCAL"
                elif op_tipo == "2":
                    tipo = "PARA_LLEVAR"
                else:
                    print(" Opción inválida")
                    continue

                mesa = None

                cliente = input("Nombre del cliente: ") or "Consumidor Final"
                
                if tipo == "EN_LOCAL":
                    restaurante.mostrar_mesas()
                    num_mesa = int(input("Seleccione mesa: "))
                    mesa = restaurante.buscar_mesa(num_mesa)

                    if not mesa:
                        print(" Mesa no existe")
                        continue

                    if mesa.ocupada:
                        print("Mesa ocupada")
                        continue
                
                    print("Método de pago:")
                    print("1. Efectivo")
                    print("2. QR")
                    op_pago = input("Seleccione: ")

                    if op_pago == "1":
                        metodo = "Efectivo"
                    elif op_pago == "2":
                        metodo = "QR"
                    else:
                        print(" Opción inválida")
                        continue
            
                    venta = Venta(pedido, metodo, tipo, mesa)

                    if venta.procesar_venta():
                        mesa.ocupar()
                        reporte.agregar_venta(venta)
                        venta.generar_comprobante(cliente)
                        print(" Venta realizada")
                        
                        pedido = Pedido(1)
                    else:
                        print(" No se pudo procesar la venta")
                
                elif tipo == "PARA_LLEVAR":

                    print("Método de pago:")
                    print("1. Efectivo")
                    print("2. QR")
                    op_pago = input("Seleccione: ")

                    if op_pago == "1":
                        metodo = "Efectivo"
                    elif op_pago == "2":
                        metodo = "QR"
                    else:
                        print(" Opción inválida")
                        continue

                    venta = Venta(pedido, metodo, tipo)

                    if venta.procesar_venta():
                        reporte.agregar_venta(venta)
                        venta.generar_comprobante(cliente)

                        print(" Venta realizada (Para llevar)")
                        pedido = Pedido(1)
                    else:
                        print("No se pudo procesar la venta")
                                                
                
            elif opcion == "0":
                print("Saliendo...")
                break

    
def modo_admin(inventario, reporte):
        while True:
            print("\n--- ADMIN ---")
            print("1. Agregar producto")
            print("2. Modificar producto")
            print("3. Eliminar producto")
            print("4. Mostrar productos")
            print("5. Mostrar reporte")
            print("0. Volver")

            opcion = input("Seleccione: ")

            if opcion == "1":
                codigo = input("Código: ")
                while codigo == "":
                        codigo= input(" El codigo no puede estar vacio: ")
                if inventario.buscar_producto(codigo):
                    print("Ese código ya existe")
                else:
                    nombre = input("Nombre: ")
                    if nombre == "":
                        print(" El nombre no debe estar vacio")
                    precio = verificarPrecio("Precio: ")
                    categoria = input("Categoría: ")
                    if nombre == "":
                        print("Debe tener alguna categoria")
                    stock = int(input("Stock: "))
                    
                    producto = Producto(codigo, nombre, precio, categoria, stock)
                    inventario.agregar_producto(producto)
                    print("Producto agregado correctamente")

            elif opcion == "2":
                codigo = input("Código del producto a modificar: ")

                producto = inventario.buscar_producto(codigo)

                if producto:
                    print("Producto encontrado. Ingrese nuevos datos:")

                    producto.nombre = input("Nuevo nombre: ")
                    producto.precio = verificarPrecio("Nuevo precio: ")
                    producto.categoria = input("Nueva categoría: ")
                    producto.stock = int(input("Nuevo stock: "))

                    print("Producto actualizado correctamente")
                else:
                    print("Producto no encontrado")

            elif opcion == "3":
                codigo = input("Código del producto a eliminar: ")

                producto = inventario.buscar_producto(codigo)

                if producto:
                    inventario.productos.remove(producto)
                    print("Producto eliminado correctamente")
                else:
                    print("Producto no encontrado")

            elif opcion == "4":
                inventario.mostrar_productos()
            
            elif opcion == "5":
                reporte.mostrar_ventas()
                reporte.productos_mas_vendidos()
                reporte.total_ingresos()
                print("\n Fecha \n" + str(date.today()))

            elif opcion == "0":
                break

def verificarPrecio(mensaje):
    while True:
        try:
            pre = float(input(mensaje))
            if pre > 0:
                return pre
            else:
                print("Ingrese un valor mayor a 0")
        except ValueError:
            print("Ingrese un precio válido")

def main():
    inventario = Inventario()
    reporte = Reporte()
    pedido = Pedido(1)
    
    restaurante = Restaurante()
    for i in range(1, 10):  
        restaurante.agregar_mesa(Mesa(i))
        
    #PRODUCTOS 
    inventario.agregar_producto(Producto("1", "Entero", 150, "Piques",15))
    inventario.agregar_producto(Producto("2", "Medio", 95, "Piques", 20))
    inventario.agregar_producto(Producto("3", "Personal", 50, "Piques", 30))
    inventario.agregar_producto(Producto("4", "Trimixto",59, "Picantes", 20))
    inventario.agregar_producto(Producto("5", "Mixto", 49, "Picantes", 25))
    inventario.agregar_producto(Producto("6", "Lengua", 49, "Picantes", 30))
    inventario.agregar_producto(Producto("7", "Pollo", 44, "Picantes", 25))
    inventario.agregar_producto(Producto("8", "Filete de lengua ", 12,"Extras", 20))
    inventario.agregar_producto(Producto("9", "Porcion de arroz", 10,"Extras", 30))
    inventario.agregar_producto(Producto("10", "Porcion de papa frita", 10,"Extras", 30))
    inventario.agregar_producto(Producto("11", "Coca Cola personal 500ml ", 8 ,"Bebidas", 40))
    inventario.agregar_producto(Producto("12", "Sprite personal 500ml", 8, "Bebidas", 30))
    inventario.agregar_producto(Producto("13", "Coca Cola 2 Lts", 20 , "Bebidas", 30))
    inventario.agregar_producto(Producto("14", "Sprite 2 Lts", 20, "Bebidas", 30))
    

    while True:
        print("\n1. Cliente")
        print("2. Administrador")
        print("0. Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            modo_cliente(inventario, reporte,restaurante)

        elif opcion == "2":
            modo_admin(inventario, reporte)

        elif opcion == "0":
            break

if __name__ == "__main__":
    main()