# Módulo que define la clase Bebida
# Es una clase HIJA: HEREDA de Producto y agrega los atributos propios
# de una bebida (volumen en mililitros y tipo de bebida).

from modelos.producto import Producto


class Bebida(Producto):
    """Clase hija que representa una bebida disponible en el restaurante."""

    def __init__(
        self,
        nombre: str,
        precio: float,
        volumen_ml: int,
        tipo_bebida: str,
        disponible: bool = True
    ):
        # super() reutiliza el constructor de Producto para nombre, precio
        # (con su validación) y disponibilidad, evitando repetir código.
        super().__init__(nombre, precio, disponible)

        # Atributos propios de una bebida (NO existen en la clase padre)
        self.volumen_ml: int = volumen_ml    # Volumen de la bebida en mililitros
        self.tipo_bebida: str = tipo_bebida  # Ej: gaseosa, jugo natural, agua, batido

    def mostrar_informacion(self) -> str:
        """
        Sobrescribe (override) el método de Producto para incluir los datos
        propios de la bebida. Esta sobrescritura es la que permite el
        POLIMORFISMO al recorrer una lista mixta de productos en Restaurante.
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return (
            f"[Bebida] {self.nombre} | Tipo: {self.tipo_bebida} | "
            f"Precio: ${self.obtener_precio():.2f} | "
            f"Volumen: {self.volumen_ml} ml | {estado}"
        )
