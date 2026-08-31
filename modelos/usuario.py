class Usuario:
    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion: str = identificacion
        self.nombre: str = nombre
        self.correo: str = correo

    def mostrar_informacion(self) -> str:
        return (f"ID: {self.identificacion:<10} | Usuario: {self.nombre:<20} | "
                f"Correo: {self.correo}")

    def to_dict(self) -> dict:
        """Convierte el usuario a un diccionario compatible con JSON"""
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "correo": self.correo,
        }

    def __str__(self) -> str:
        return self.mostrar_informacion()