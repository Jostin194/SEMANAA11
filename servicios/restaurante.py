from typing import Dict, List, Optional, Set

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class Restaurante:
    def __init__(self, nombre_restaurante: str) -> None:
        self.nombre_restaurante: str = nombre_restaurante

        # Lista administra colecciones dinámicas de objetos
        self.lista_productos: List[Producto] = []
        self.lista_usuarios: List[Usuario] = []
        self.lista_ventas: List[Venta] = []

    # ------------------------------------------------------------------
    # CARGA INICIAL (usada por main.py junto con ArchivoServicio)
    # ------------------------------------------------------------------
    def cargar_productos(self, productos: List[Producto]) -> None:
        self.lista_productos = list(productos)

    def cargar_usuarios(self, usuarios: List[Usuario]) -> None:
        self.lista_usuarios = list(usuarios)

    def cargar_ventas(self, ventas: List[Venta]) -> None:
        self.lista_ventas = list(ventas)

    # ------------------------------------------------------------------
    # PRODUCTOS
    # ------------------------------------------------------------------
    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            print(f"\n[ERROR] Ya existe un producto registrado con el código '{producto.codigo}'.")
            return False
        self.lista_productos.append(producto)
        print(f"\n[EXITO] Producto '{producto.nombre}' registrado correctamente.")
        return True

    def buscar_producto(self, codigo: str) -> Optional[Producto]:
        for producto in self.lista_productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_producto(self, codigo: str, nombre: Optional[str] = None,
                             categoria: Optional[str] = None,
                             precio: Optional[float] = None) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            print(f"\n[ERROR] No existe un producto con el código '{codigo}'.")
            return False

        if nombre:
            producto.nombre = nombre
        if categoria:
            producto.categoria = categoria
        if precio is not None:
            producto.cambiar_precio(precio)

        print(f"\n[EXITO] Producto '{codigo}' actualizado correctamente.")
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            print(f"\n[ERROR] No existe un producto con el código '{codigo}'.")
            return False
        self.lista_productos.remove(producto)
        print(f"\n[EXITO] Producto '{codigo}' eliminado correctamente.")
        return True

    def listar_productos(self) -> None:
        print("=" * 85)
        print(f" LISTADO DE PRODUCTOS - {self.nombre_restaurante.upper()} ".center(85, "="))
        print("=" * 85)
        if not self.lista_productos:
            print("No hay productos registrados en el menú actualmente.")
        else:
            for producto in self.lista_productos:
                print(producto.mostrar_informacion())
        print("=" * 85)

    def obtener_categorias(self) -> Set[str]:
        # Conjunto: obtiene las categorías sin elementos duplicados
        return {producto.categoria for producto in self.lista_productos}

    def mostrar_categorias(self) -> None:
        categorias = self.obtener_categorias()
        print("=" * 75)
        print(" CATEGORÍAS DE PRODUCTOS REGISTRADAS ".center(75, "="))
        print("=" * 75)
        if not categorias:
            print("No hay categorías registradas todavía.")
        else:
            for categoria in sorted(categorias):
                print(f"- {categoria}")
        print("=" * 75)

    # ------------------------------------------------------------------
    # USUARIOS
    # ------------------------------------------------------------------
    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            print(f"\n[ERROR] Ya existe un usuario registrado con la identificación "
                  f"'{usuario.identificacion}'.")
            return False
        self.lista_usuarios.append(usuario)
        print(f"\n[EXITO] Usuario '{usuario.nombre}' registrado correctamente.")
        return True

    def buscar_usuario(self, identificacion: str) -> Optional[Usuario]:
        for usuario in self.lista_usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    def listar_usuarios(self) -> None:
        print("=" * 75)
        print(" LISTADO DE USUARIOS REGISTRADOS ".center(75, "="))
        print("=" * 75)
        if not self.lista_usuarios:
            print("No hay usuarios registrados en el sistema.")
        else:
            for usuario in self.lista_usuarios:
                print(usuario.mostrar_informacion())
        print("=" * 75)

    # ------------------------------------------------------------------
    # VENTAS (relación Usuario + Producto -> Venta)
    # ------------------------------------------------------------------
    def vender_producto(self, identificacion_usuario: str, codigo_producto: str,
                         cantidad: int) -> bool:
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None:
            print(f"\n[ERROR] No existe un usuario con la identificación '{identificacion_usuario}'.")
            return False
        if producto is None:
            print(f"\n[ERROR] No existe un producto con el código '{codigo_producto}'.")
            return False
        if cantidad <= 0:
            print("\n[ERROR] La cantidad a vender debe ser mayor que cero.")
            return False
        if producto.stock < cantidad:
            print(f"\n[ERROR] Stock insuficiente. Stock disponible de '{producto.nombre}': {producto.stock}.")
            return False

        # producto.vender() valida y descuenta el stock 
        if not producto.vender(cantidad):
            print(f"\n[ERROR] No fue posible completar la venta de '{producto.nombre}'.")
            return False

        nueva_venta = Venta(usuario.identificacion, producto.codigo, cantidad)
        self.lista_ventas.append(nueva_venta)
        print(f"\n[EXITO] Venta registrada: {cantidad} x '{producto.nombre}' "
              f"para el usuario '{usuario.nombre}'. Stock restante: {producto.stock}.")
        return True

    def consultar_ventas_usuario(self, identificacion_usuario: str) -> List[Venta]:
        # Recorrido y filtrado de la colección de ventas por usuario
        ventas_usuario: List[Venta] = []
        for venta in self.lista_ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)
        return ventas_usuario