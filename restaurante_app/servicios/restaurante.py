# Módulo que define la clase Restaurante
# Actúa como clase de SERVICIO: administra una lista de productos
# (objetos Platillo o Bebida) y organiza cómo se muestra su información.

from modelos.producto import Producto


class Restaurante:
    """Clase de servicio que administra una lista de productos registrados."""

    def __init__(self, nombre: str, direccion: str):
        # Atributos básicos del restaurante
        self.nombre: str = nombre        # Nombre del restaurante
        self.direccion: str = direccion  # Dirección física

        # Lista que almacena objetos Producto (en la práctica, Platillo o Bebida)
        self.lista_productos: list = []

    def agregar_producto(self, producto: Producto) -> None:
        """Agrega un producto (Platillo o Bebida) al menú del restaurante."""
        self.lista_productos.append(producto)
        print(f"  [+] Producto registrado: {producto}")

    def mostrar_productos(self) -> None:
        """
        Recorre la lista de productos y muestra su información llamando
        a mostrar_informacion() en cada uno. Aunque el código es el mismo
        para todos los objetos, cada uno ejecuta SU PROPIA versión del
        método según sea Platillo o Bebida: esto es POLIMORFISMO.
        """
        print(f"\n{'=' * 60}")
        print(f"  MENÚ DE {self.nombre.upper()}")
        print(f"{'=' * 60}")
        if not self.lista_productos:
            print("  No hay productos registrados.")
        else:
            for indice, producto in enumerate(self.lista_productos, start=1):
                print(f"  {indice}. {producto.mostrar_informacion()}")
        print(f"{'=' * 60}")

    def __str__(self) -> str:
        """Representación en texto del restaurante."""
        return (
            f"Restaurante: {self.nombre} | Dirección: {self.direccion} | "
            f"Productos registrados: {len(self.lista_productos)}"
        )
