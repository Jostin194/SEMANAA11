import json
from pathlib import Path
from typing import List

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class ArchivoServicio:
    def __init__(self, ruta_productos: str = "datos/productos.json",
                 ruta_usuarios: str = "datos/usuarios.json",
                 ruta_ventas: str = "datos/ventas.json") -> None:
        self.ruta_productos: Path = Path(ruta_productos)
        self.ruta_usuarios: Path = Path(ruta_usuarios)
        self.ruta_ventas: Path = Path(ruta_ventas)

        for ruta in (self.ruta_productos, self.ruta_usuarios, self.ruta_ventas):
            ruta.parent.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Lectura y escritura genérica reutilizada por las tres colecciones
    # ------------------------------------------------------------------
    def _leer_json(self, ruta: Path) -> list:
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except FileNotFoundError:
            print(f"[INFO] No se encontró '{ruta.name}'. Se iniciará con la colección vacía.")
            return []
        except json.JSONDecodeError:
            print(f"[ERROR] '{ruta.name}' no tiene un formato JSON válido. Se iniciará con la colección vacía.")
            return []
        except PermissionError:
            print(f"[ERROR] No hay permisos suficientes para leer '{ruta.name}'.")
            return []

    def _escribir_json(self, ruta: Path, registros: list) -> None:
        try:
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(registros, archivo, indent=4, ensure_ascii=False)
        except PermissionError:
            print(f"[ERROR] No hay permisos suficientes para escribir en '{ruta.name}'.")

    # ------------------------------------------------------------------
    # PRODUCTOS
    # ------------------------------------------------------------------
    def cargar_productos(self) -> List[Producto]:
        productos: List[Producto] = []
        for registro in self._leer_json(self.ruta_productos):
            try:
                productos.append(Producto(
                    codigo=registro["codigo"],
                    nombre=registro["nombre"],
                    categoria=registro["categoria"],
                    precio=registro["precio"],
                    disponible=registro.get("disponible", True),
                    stock=registro.get("stock", 0),
                ))
            except KeyError as clave_faltante:
                print(f"[ERROR] Registro incompleto en 'productos.json' (falta {clave_faltante}). Se omite.")
            except ValueError:
                print("[ERROR] Un registro de 'productos.json' contiene datos inválidos. Se omite.")
        return productos

    def guardar_productos(self, productos: List[Producto]) -> None:
        registros = [producto.to_dict() for producto in productos]
        self._escribir_json(self.ruta_productos, registros)

    # ------------------------------------------------------------------
    # USUARIOS
    # ------------------------------------------------------------------
    def cargar_usuarios(self) -> List[Usuario]:
        usuarios: List[Usuario] = []
        for registro in self._leer_json(self.ruta_usuarios):
            try:
                usuarios.append(Usuario(
                    identificacion=registro["identificacion"],
                    nombre=registro["nombre"],
                    correo=registro["correo"],
                ))
            except KeyError as clave_faltante:
                print(f"[ERROR] Registro incompleto en 'usuarios.json' (falta {clave_faltante}). Se omite.")
            except ValueError:
                print("[ERROR] Un registro de 'usuarios.json' contiene datos inválidos. Se omite.")
        return usuarios

    def guardar_usuarios(self, usuarios: List[Usuario]) -> None:
        registros = [usuario.to_dict() for usuario in usuarios]
        self._escribir_json(self.ruta_usuarios, registros)

    # ------------------------------------------------------------------
    # VENTAS
    # ------------------------------------------------------------------
    def cargar_ventas(self) -> List[Venta]:
        ventas: List[Venta] = []
        for registro in self._leer_json(self.ruta_ventas):
            try:
                ventas.append(Venta(
                    usuario_id=registro["usuario_id"],
                    producto_codigo=registro["producto_codigo"],
                    cantidad=registro["cantidad"],
                ))
            except KeyError as clave_faltante:
                print(f"[ERROR] Registro incompleto en 'ventas.json' (falta {clave_faltante}). Se omite.")
            except ValueError:
                print("[ERROR] Un registro de 'ventas.json' contiene datos inválidos. Se omite.")
        return ventas

    def guardar_ventas(self, ventas: List[Venta]) -> None:
        registros = [venta.to_dict() for venta in ventas]
        self._escribir_json(self.ruta_ventas, registros)