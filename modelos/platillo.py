# Importamos la clase padre Producto
from .producto import Producto

# Clase hija Platillo: hereda de Producto
class Platillo(Producto):
    def __init__(self, nombre, precio, calorias, disponible=True):
        # Llamamos al constructor de la clase padre
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias

    # Polimorfismo: sobrescribimos el método mostrar_informacion()
    def mostrar_informacion(self):
        return (f"Platillo: {self.nombre} | Calorías: {self.calorias} | "
                f"Precio: ${self.obtener_precio()}")
