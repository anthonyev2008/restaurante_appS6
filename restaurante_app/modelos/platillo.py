# Módulo que define la clase Platillo
# Es una clase HIJA: HEREDA de Producto y agrega los atributos propios
# de un plato de comida (tipo de platillo y tiempo de preparación).

from modelos.producto import Producto


class Platillo(Producto):
    """Clase hija que representa un platillo (plato de comida) del restaurante."""

    def __init__(
        self,
        nombre: str,
        precio: float,
        tipo_platillo: str,
        tiempo_preparacion: int,
        disponible: bool = True
    ):
        # super() reutiliza el constructor de Producto para nombre, precio
        # (con su validación) y disponibilidad, evitando repetir código.
        super().__init__(nombre, precio, disponible)

        # Atributos propios de un platillo (NO existen en la clase padre)
        self.tipo_platillo: str = tipo_platillo            # Ej: entrada, plato fuerte, postre
        self.tiempo_preparacion: int = tiempo_preparacion  # Tiempo estimado en minutos

    def mostrar_informacion(self) -> str:
        """
        Sobrescribe (override) el método de Producto para incluir los datos
        propios del platillo. Esta sobrescritura es la que permite el
        POLIMORFISMO al recorrer una lista mixta de productos en Restaurante.
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return (
            f"[Platillo] {self.nombre} | Tipo: {self.tipo_platillo} | "
            f"Precio: ${self.obtener_precio():.2f} | "
            f"Preparación: {self.tiempo_preparacion} min | {estado}"
        )
