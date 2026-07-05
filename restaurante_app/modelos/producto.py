# Módulo que define la clase Producto del restaurante
# Es la clase PADRE de la jerarquía: agrupa los atributos y comportamientos
# comunes a cualquier producto del menú (nombre, precio y disponibilidad).
# Las clases hijas Platillo y Bebida heredarán de esta clase.


class Producto:
    """Clase padre que representa un producto general del restaurante."""

    def __init__(self, nombre: str, precio: float, disponible: bool = True):
        # Atributos comunes a todo producto del restaurante
        self.nombre: str = nombre              # Nombre del producto
        self.__precio: float = 0.0             # Atributo ENCAPSULADO (privado por doble guion bajo)
        self.cambiar_precio(precio)            # Se asigna a través del método con validación
        self.disponible: bool = disponible     # Indica si el producto puede venderse actualmente

    def obtener_precio(self) -> float:
        """Método de acceso (getter): devuelve el precio actual del producto."""
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float) -> None:
        """
        Método de modificación (setter): actualiza el precio validando que
        sea un valor mayor a cero. Como __precio es privado, ningún código
        externo puede modificarlo directamente sin pasar por esta validación.
        """
        if nuevo_precio <= 0:
            raise ValueError("El precio no puede ser negativo ni igual a cero.")
        self.__precio = nuevo_precio

    def mostrar_informacion(self) -> str:
        """
        Retorna la información básica del producto.
        Las clases hijas Platillo y Bebida SOBRESCRIBEN este método para
        mostrar información específica de cada una (esto es polimorfismo).
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Producto: {self.nombre} | Precio: ${self.obtener_precio():.2f} | {estado}"

    def __str__(self) -> str:
        """Representación en texto corta del producto."""
        return f"{self.nombre} (${self.obtener_precio():.2f})"
