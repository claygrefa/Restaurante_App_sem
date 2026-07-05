# Clase padre Producto: representa cualquier producto del restaurante
class Producto:
    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        self.__precio = precio      # atributo encapsulado (privado)
        self.disponible = disponible

    # Getter: permite obtener el precio sin acceder directamente al atributo privado
    def obtener_precio(self):
        return self.__precio

    # Setter: permite cambiar el precio con validación
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio <= 0:
            # Evita precios inválidos
            raise ValueError("El precio debe ser mayor a cero.")
        self.__precio = nuevo_precio

    # Método general para mostrar información del producto
    def mostrar_informacion(self):
        return f"{self.nombre} - Precio: ${self.__precio}"
