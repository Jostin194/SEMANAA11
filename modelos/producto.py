class Producto:
    """Representa un producto del restaurante (código, nombre, categoría, precio y stock)."""

    def __init__(self, codigo: str, nombre: str, categoria: str,
                 precio: float, disponible: bool = True, stock: int = 0) -> None:
        self.codigo: str = codigo
        self.nombre: str = nombre
        self.categoria: str = categoria
        self.disponible: bool = disponible
        self.stock: int = stock if stock >= 0 else 0

        # Atributo encapsulado para el precio
        self.__precio: float = 0.0
        self.cambiar_precio(precio)

    def obtener_precio(self) -> float:
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float) -> None:
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(f"[ERROR] El precio de '{self.nombre}' debe ser mayor a 0. Operación rechazada.")

    def vender(self, cantidad: int) -> bool:
        """Disminuye el stock si la cantidad es válida. Nunca deja el stock en negativo."""
        if cantidad <= 0 or cantidad > self.stock:
            return False
        self.stock -= cantidad
        return True

    def mostrar_informacion(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return (f"[{self.codigo}] Producto: {self.nombre:<18} | "
                f"Cat: {self.categoria:<10} | Precio: ${self.obtener_precio():.2f} | "
                f"Stock: {self.stock:<4} | Estado: {estado}")

    def to_dict(self) -> dict:
        """Convierte el producto a un diccionario compatible con JSON, para su persistencia."""
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.obtener_precio(),
            "disponible": self.disponible,
            "stock": self.stock,
        }

    def __str__(self) -> str:
        return self.mostrar_informacion()