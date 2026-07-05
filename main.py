# Importamos las clases necesarias
from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Función principal del programa
def main():
    # Creamos un objeto restaurante
    restaurante = Restaurante()

    # Creamos objetos de tipo Platillo
    p1 = Platillo("Arroz con pollo", 5.50, 650)
    p2 = Platillo("Encebollado", 4.00, 550)

    # Creamos objetos de tipo Bebida
    b1 = Bebida("Jugo de naranja", 2.00, 300)
    b2 = Bebida("Cola", 1.50, 355)

    # Agregamos los productos al restaurante
    restaurante.agregar_producto(p1)
    restaurante.agregar_producto(p2)
    restaurante.agregar_producto(b1)
    restaurante.agregar_producto(b2)

    # Mostramos el menú completo
    restaurante.mostrar_menu()

# Punto de entrada del programa
if __name__ == "__main__":
    main()
