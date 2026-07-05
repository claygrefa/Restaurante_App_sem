# Clase de servicio: administra los productos del restaurante
class Restaurante:
    def __init__(self):
        # Lista donde se guardarán platillos y bebidas
        self.productos = []

    # Agrega un producto a la lista
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Muestra todos los productos registrados
    def mostrar_menu(self):
        print("\n--- MENÚ DEL RESTAURANTE ---")
        for p in self.productos:
            # Polimorfismo: cada clase hija usa su propia versión del método
            print(p.mostrar_informacion())
