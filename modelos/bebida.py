# Importamos la clase padre Producto
from .producto import Producto

# Clase hija Bebida: hereda de Producto
class Bebida(Producto):
    def __init__(self, nombre, precio, volumen_ml, disponible=True):
        # Llamamos al constructor de la clase padre
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    # Polimorfismo: sobrescribimos el método mostrar_informacion()
    def mostrar_informacion(self):
        return (f"Bebida: {self.nombre} | Volumen: {self.volumen_ml} ml | "
                f"Precio: ${self.obtener_precio()}")
