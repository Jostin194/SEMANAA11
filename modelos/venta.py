class Venta:
    def __init__(self, usuario_id: str, producto_codigo: str, cantidad: int) -> None:
        self.usuario_id: str = usuario_id
        self.producto_codigo: str = producto_codigo
        self.cantidad: int = cantidad

    def to_dict(self) -> dict:
        """Convierte la venta a un diccionario compatible con JSON, para su persistencia."""
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad,
        }

    def __str__(self) -> str:
        return f"Usuario: {self.usuario_id} | Producto: {self.producto_codigo} | Cantidad: {self.cantidad}"