"""
Punto de arranque del sistema restaurante_app de Pizzería Tarco.

Crea instancias de Platillo y Bebida propias de una pizzería y restaurante de comida italiana, las
registra en el servicio Restaurante y muestra la información resultante
en consola, demostrando herencia, encapsulación y polimorfismo.
"""

from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():
    """Función principal que ejecuta el flujo del programa."""

    # Creamos el servicio principal del restaurante
    restaurante = Restaurante("Pizzería Tarco")

    # Creación de objetos Platillo (clase hija de Producto)
    platillo_uno = platillo_uno = Platillo(
        nombre="Pizza margarita",
        precio=14.0,
        tipo_platillo="Plato fuerte",
        calorias=850
    )

    platillo_dos = platillo_dos = Platillo(
        nombre="Lasaña de carne",
        precio=11.0,
        tipo_platillo="Plato fuerte",
        calorias=700
    )

    # Creación de objetos Bebida (clase hija de Producto)
    bebida_uno = bebida_uno = Bebida(
        nombre="Gaseosa Naranja",
        precio=2.0,
        volumen_ml=400,
        tipo_bebida="Gaseosa"
    )

    bebida_dos = bebida_dos = Bebida(
        nombre="Té helado",
        precio=1.8,
        volumen_ml=350,
        tipo_bebida="Natural"
    )

    # Registramos los productos en el restaurante
    restaurante.agregar_producto(platillo_uno)
    restaurante.agregar_producto(platillo_dos)
    restaurante.agregar_producto(bebida_uno)
    restaurante.agregar_producto(bebida_dos)

    # Mostramos el menú completo (demostración de polimorfismo)
    restaurante.mostrar_menu()

    # Demostración de encapsulación: obtener_precio() y cambiar_precio()
    # controlan el acceso al atributo privado __precio
    print("\n--- Prueba de encapsulación sobre el precio ---")
    print(f"Precio actual de '{platillo_uno.nombre}': ${platillo_uno.obtener_precio():.2f}")

    platillo_uno.cambiar_precio(15.0)
    print(f"Nuevo precio de '{platillo_uno.nombre}': ${platillo_uno.obtener_precio():.2f}")

    # Intento de asignar un precio inválido (debe ser rechazado)
    platillo_uno.cambiar_precio(-5)


if __name__ == "__main__":
    main()
