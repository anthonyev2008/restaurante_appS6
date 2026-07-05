# Punto de arranque del programa
# Crea objetos Platillo y Bebida, los registra en el servicio Restaurante
# y muestra el resultado en consola.

from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():
    """Función principal que ejecuta el sistema de gestión del restaurante."""

    print("\n" + "=" * 60)
    print("  SISTEMA DE GESTIÓN - RESTAURANTE EL BUEN SABOR")
    print("=" * 60)

    # Creación del objeto Restaurante (servicio principal)
    mi_restaurante = Restaurante(
        nombre="El Buen Sabor",
        direccion="Av. Amazonas 1234, Quito"
    )
    print(f"\nRestaurante creado: {mi_restaurante}")

    # ---- Creación de objetos Platillo (clase hija) ----
    print("\n--- Registrando platillos ---")

    platillo_1 = Platillo(
        nombre="Lomo Saltado",
        precio=12.50,
        tipo_platillo="Plato fuerte",
        tiempo_preparacion=20
    )

    platillo_2 = Platillo(
        nombre="Ensalada César",
        precio=7.00,
        tipo_platillo="Entrada",
        tiempo_preparacion=10
    )

    mi_restaurante.agregar_producto(platillo_1)
    mi_restaurante.agregar_producto(platillo_2)

    # ---- Creación de objetos Bebida (clase hija) ----
    print("\n--- Registrando bebidas ---")

    bebida_1 = Bebida(
        nombre="Jugo de Naranja",
        precio=2.75,
        volumen_ml=400,
        tipo_bebida="Jugo natural"
    )

    bebida_2 = Bebida(
        nombre="Gaseosa Cola",
        precio=2.00,
        volumen_ml=500,
        tipo_bebida="Gaseosa"
    )

    mi_restaurante.agregar_producto(bebida_1)
    mi_restaurante.agregar_producto(bebida_2)

    # ---- Mostrar el menú completo (aquí se evidencia el polimorfismo) ----
    mi_restaurante.mostrar_productos()

    # ---- Demostración de encapsulación ----
    print("\n--- Demostración de encapsulación ---")
    print(f"  Precio actual de '{platillo_1.nombre}': ${platillo_1.obtener_precio():.2f}")
    platillo_1.cambiar_precio(13.00)
    print(f"  Precio actualizado de '{platillo_1.nombre}': ${platillo_1.obtener_precio():.2f}")

    # Intento de asignar un precio inválido: la validación debe rechazarlo
    try:
        platillo_1.cambiar_precio(-5)
    except ValueError as error:
        print(f"  [!] No se pudo actualizar el precio: {error}")

    print("\n" + "=" * 60)
    print("  Programa finalizado correctamente.")
    print("=" * 60 + "\n")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
