from typing import Callable, Dict

from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio
from modelos.producto import Producto
from modelos.usuario import Usuario

# Tupla opciones del menú principal información estable durante la ejecución
OPCIONES_MENU: tuple = (
    "1. Registrar producto",
    "2. Buscar producto",
    "3. Actualizar producto",
    "4. Eliminar producto",
    "5. Listar productos",
    "6. Registrar usuario",
    "7. Listar usuarios",
    "8. Mostrar categorías",
    "9. Vender producto",
    "10. Consultar ventas de un usuario",
    "11. Salir",
)


def mostrar_menu() -> None:
    print("\n" + "=" * 48)
    print("SISTEMA DE RESTAURANTE".center(48))
    print("=" * 48)
    for indice, opcion in enumerate(OPCIONES_MENU, start=1):
        print(opcion)
        if indice in (5, 7, 8):
            print("-" * 48)
    print("=" * 48)


# ----------------------------------------------------------------------
# PRODUCTOS
# ----------------------------------------------------------------------
def registrar_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- REGISTRAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto: ").strip()
    nombre = input("Ingrese el nombre del producto: ").strip()
    categoria = input("Ingrese la categoría: ").strip()
    try:
        precio = float(input("Ingrese el precio: "))
        stock = int(input("Ingrese el stock disponible: "))
        nuevo_producto = Producto(codigo, nombre, categoria, precio, stock=stock)
        if restaurante.registrar_producto(nuevo_producto):
            archivo_servicio.guardar_productos(restaurante.lista_productos)
    except ValueError:
        print("\n[ERROR] El precio y el stock deben ser valores numéricos válidos.")


def buscar_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- BUSCAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a buscar: ").strip()
    producto = restaurante.buscar_producto(codigo)
    if producto is not None:
        print(f"\n{producto.mostrar_informacion()}")
    else:
        print(f"\n[ERROR] No se encontró ningún producto con el código '{codigo}'.")


def actualizar_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- ACTUALIZAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a actualizar: ").strip()
    nombre = input("Nuevo nombre (Enter para mantener el actual): ").strip()
    categoria = input("Nueva categoría (Enter para mantener la actual): ").strip()
    precio_texto = input("Nuevo precio (Enter para mantener el actual): ").strip()
    try:
        precio = float(precio_texto) if precio_texto else None
        actualizado = restaurante.actualizar_producto(
            codigo,
            nombre=nombre or None,
            categoria=categoria or None,
            precio=precio,
        )
        if actualizado:
            archivo_servicio.guardar_productos(restaurante.lista_productos)
    except ValueError:
        print("\n[ERROR] El precio debe ser un número válido.")


def eliminar_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- ELIMINAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip()
    if restaurante.eliminar_producto(codigo):
        archivo_servicio.guardar_productos(restaurante.lista_productos)


def listar_productos(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print()
    restaurante.listar_productos()


def mostrar_categorias(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print()
    restaurante.mostrar_categorias()


# ----------------------------------------------------------------------
# USUARIOS
# ----------------------------------------------------------------------
def registrar_usuario(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- REGISTRAR USUARIO ---")
    identificacion = input("Ingrese la identificación (Cédula/RUC): ").strip()
    nombre = input("Ingrese el nombre completo del usuario: ").strip()
    correo = input("Ingrese el correo electrónico: ").strip()
    if identificacion and nombre and correo:
        nuevo_usuario = Usuario(identificacion, nombre, correo)
        if restaurante.registrar_usuario(nuevo_usuario):
            archivo_servicio.guardar_usuarios(restaurante.lista_usuarios)
    else:
        print("\n[ERROR] Todos los campos son obligatorios para registrar un usuario.")


def listar_usuarios(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print()
    restaurante.listar_usuarios()


# ----------------------------------------------------------------------
# VENTAS
# ----------------------------------------------------------------------
def vender_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- VENDER PRODUCTO ---")
    identificacion = input("Ingrese la identificación del usuario: ").strip()
    codigo = input("Ingrese el código del producto: ").strip()
    try:
        cantidad = int(input("Ingrese la cantidad a vender: "))
    except ValueError:
        print("\n[ERROR] La cantidad debe ser un número entero válido.")
        return

    if restaurante.vender_producto(identificacion, codigo, cantidad):
        archivo_servicio.guardar_ventas(restaurante.lista_ventas)
        archivo_servicio.guardar_productos(restaurante.lista_productos)


def consultar_ventas_usuario(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n--- CONSULTAR VENTAS DE UN USUARIO ---")
    identificacion = input("Ingrese la identificación del usuario: ").strip()
    ventas = restaurante.consultar_ventas_usuario(identificacion)

    print("=" * 75)
    print(f" VENTAS DEL USUARIO '{identificacion}' ".center(75, "="))
    print("=" * 75)
    if not ventas:
        print("Este usuario no registra ventas todavía.")
    else:
        for venta in ventas:
            producto = restaurante.buscar_producto(venta.producto_codigo)
            nombre_producto = producto.nombre if producto else "Producto no encontrado"
            print(f"[{venta.producto_codigo}] {nombre_producto:<20} | Cantidad: {venta.cantidad}")
    print("=" * 75)


def salir(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n¡Gracias por utilizar el Sistema de Restaurante! Saliendo...")


def main() -> None:
    archivo_servicio = ArchivoServicio(
        ruta_productos="datos/productos.json",
        ruta_usuarios="datos/usuarios.json",
        ruta_ventas="datos/ventas.json",
    )
    mi_restaurante = Restaurante("Restaurante de Mariscos")

    # Carga inicial: recupera las tres colecciones y reconstruye los objetos
    mi_restaurante.cargar_productos(archivo_servicio.cargar_productos())
    mi_restaurante.cargar_usuarios(archivo_servicio.cargar_usuarios())
    mi_restaurante.cargar_ventas(archivo_servicio.cargar_ventas())

    # Diccionario 
    acciones: Dict[str, Callable[[Restaurante, ArchivoServicio], None]] = {
        "1": registrar_producto,
        "2": buscar_producto,
        "3": actualizar_producto,
        "4": eliminar_producto,
        "5": listar_productos,
        "6": registrar_usuario,
        "7": listar_usuarios,
        "8": mostrar_categorias,
        "9": vender_producto,
        "10": consultar_ventas_usuario,
        "11": salir,
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        accion = acciones.get(opcion)
        if accion is None:
            print("\n[ERROR] Opción no válida. Por favor, intente de nuevo.")
            continue

        accion(mi_restaurante, archivo_servicio)

        if opcion == "11":
            break


if __name__ == "__main__":
    main()