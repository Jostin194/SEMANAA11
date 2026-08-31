# Sistema de Gestión de Restaurante (restaurante_app)
**Nombre:** Jostin Steeven Villalta Coello

## Descripción del Sistema Desarrollado
Solución basada en el diseño de un sistema modular de gestión de restaurante utilizando los principios de la Programación Orientada a Objetos (POO) en Python y aplicando de forma práctica el principio de Responsabilidad Única. Esta semana el sistema evoluciona incorporando **relaciones y operaciones entre objetos**: las colecciones ya no solo almacenan productos y usuarios de forma independiente, sino que también permiten registrar la **venta de productos**, relacionando a un usuario con el producto que adquiere, validando el stock disponible y descontándolo correctamente.

La persistencia se amplía esta semana a **productos, usuarios y ventas**. El sistema conserva el registro, la búsqueda, la actualización, la eliminación y el listado de productos, el registro y listado de usuarios, e incorpora la venta de productos y la consulta de ventas por usuario, sin alterar innecesariamente la arquitectura ni las responsabilidades ya establecidas.

**Estructura:** Desarrollado bajo un esquema modular estructurado dentro de la carpeta principal `restaurante_app/`, distribuyendo sus componentes en los paquetes `modelos/`, `servicios/`, la carpeta `datos/` destinada exclusivamente a la persistencia, y el script de arranque principal `main.py`.

### Componentes de los Modelos (`modelos/`):
* **Clase Producto (`producto.py`):** Clase que representa un artículo del menú del restaurante. Define atributos esenciales fuertemente tipados (`codigo: str`, `nombre: str`, `categoria: str`, `disponible: bool` y `stock: int`). Incorpora un mecanismo de encapsulamiento para el precio (`__precio`) con métodos de acceso seguro (`obtener_precio`, `cambiar_precio`) que validan que el valor sea estrictamente mayor a cero. Incorpora el método `vender(cantidad)`, que valida y descuenta el stock sin permitir nunca que quede en negativo, y el método `to_dict()`, que convierte el objeto a un diccionario compatible con JSON para su persistencia.
* **Clase Usuario (`usuario.py`):** Clase general que representa a cualquier persona registrada en el sistema, sin implementar todavía una jerarquía adicional de tipos de usuario. Contiene los atributos `identificacion: str`, `nombre: str` y `correo: str`, su método `mostrar_informacion()` y el método `to_dict()` para su persistencia en JSON.
* **Clase Venta (`venta.py`):** Nueva clase que representa la relación entre un `Usuario` y un `Producto` vendido. Conserva las referencias mínimas necesarias para reconstruir la operación: `usuario_id: str`, `producto_codigo: str` y `cantidad: int`, además de su propio método `to_dict()` para su persistencia.

### Componentes del Servicio (`servicios/`):
* **Clase Restaurante (`restaurante.py`):** Representa la capa lógica y de negocio que administra de forma centralizada las colecciones de datos en memoria. Mantiene una lista independiente para productos (`lista_productos: List[Producto]`), usuarios (`lista_usuarios: List[Usuario]`) y ventas (`lista_ventas: List[Venta]`). Proporciona los métodos para registrar, buscar, actualizar y eliminar productos, registrar y buscar usuarios, obtener las categorías únicas mediante un conjunto, e incorpora la operación principal de esta semana: `vender_producto(identificacion_usuario, codigo_producto, cantidad)`, que valida que el usuario y el producto existan, que la cantidad sea mayor que cero y que exista stock suficiente antes de crear la `Venta`, agregarla a la colección y descontar el stock del producto. También incorpora `consultar_ventas_usuario()`, que recorre y filtra la colección de ventas para obtener únicamente las de un usuario.
* **Clase ArchivoServicio (`archivo_servicio.py`):** Servicio encargado exclusivamente de la persistencia de productos, usuarios y ventas. Centraliza la lectura y escritura de `datos/productos.json`, `datos/usuarios.json` y `datos/ventas.json` mediante `with open()`, `json.load()` y `json.dump()`, con codificación UTF-8. Cada método `cargar_*()` reconstruye los objetos correspondientes a partir de los registros almacenados, controlando de forma específica los errores de `FileNotFoundError`, `json.JSONDecodeError`, `PermissionError` y `KeyError`, sin detener innecesariamente la aplicación. Cada método `guardar_*()` convierte la colección actual a una lista de diccionarios mediante `to_dict()` y actualiza el archivo correspondiente.

### Punto de Entrada (`main.py`):
* **Flujo y Control de Ejecución:** Archivo de arranque del software. Al iniciar, crea el servicio `ArchivoServicio` y el servicio `Restaurante`, recupera las tres colecciones almacenadas (productos, usuarios y ventas) y las entrega al restaurante mediante `cargar_productos()`, `cargar_usuarios()` y `cargar_ventas()`. Implementa un menú interactivo infinito (`while True`) con once opciones representadas mediante una tupla estable (`OPCIONES_MENU`) y organizadas en funciones independientes asociadas a través de un diccionario (`acciones`), evitando concentrar la interacción en una cadena extensa de condicionales. Coordina el guardado en los archivos JSON correspondientes después de cada operación que modifique una colección (una venta, por ejemplo, guarda tanto `ventas.json` como `productos.json`, ya que también modifica el stock).

---

## Relación Usuario + Producto → Venta

La operación principal de esta semana es la **venta de productos**, implementada en `Restaurante.vender_producto()`. Antes de registrar la venta, el sistema comprueba en orden:

1. Que el usuario exista (`buscar_usuario`).
2. Que el producto exista (`buscar_producto`).
3. Que la cantidad solicitada sea mayor que cero.
4. Que exista stock suficiente (`producto.stock >= cantidad`).

Solo si las cuatro condiciones se cumplen se crea el objeto `Venta`, se agrega a `lista_ventas` y se descuenta el stock del producto mediante `producto.vender(cantidad)`. Si cualquier validación falla, la operación se rechaza sin alterar los datos existentes.

**Consultar ventas de un usuario:** `consultar_ventas_usuario()` recorre `lista_ventas` y filtra únicamente las que coinciden con la identificación indicada, demostrando el uso de colecciones para recorrer, comparar y filtrar objetos. `main.py` muestra el código del producto, su nombre y la cantidad adquirida en cada venta encontrada.

---

## Persistencia de Productos, Usuarios y Ventas en JSON

**Flujo de carga:** al iniciar la aplicación, `ArchivoServicio` lee cada archivo con `json.load()` y reconstruye los objetos correspondientes (`Producto`, `Usuario`, `Venta`), que se entregan al servicio `Restaurante` mediante sus respectivos métodos `cargar_*()`. El programa continúa trabajando siempre con objetos, nunca con diccionarios sueltos.

**Flujo de guardado:** cada operación que modifica una colección desencadena su guardado correspondiente:
* Registrar, actualizar o eliminar un **producto** → se guarda `productos.json`.
* Registrar un **usuario** → se guarda `usuarios.json`.
* Realizar una **venta** → se guardan tanto `ventas.json` (nueva venta) como `productos.json` (stock actualizado), ya que una sola operación modifica más de una colección.

**Manejo de excepciones aplicado:**
* `FileNotFoundError`: si alguno de los archivos JSON todavía no existe, el programa inicia normalmente con la colección vacía correspondiente.
* `json.JSONDecodeError`: si un archivo existe pero su contenido no es un JSON válido, se informa el problema y se continúa con la colección vacía.
* `PermissionError`: se controla tanto en la lectura como en la escritura de los tres archivos.
* `KeyError`: se controla al reconstruir un registro que no contenga alguna de las claves esperadas; el registro se omite sin detener el programa.
* `ValueError`: se mantiene en las validaciones propias de `Producto`, evitando que datos incorrectos detengan la aplicación.

---

## Estructuras de Datos Aplicadas

* **Lista (`list`):** utilizada en `lista_productos`, `lista_usuarios` y `lista_ventas` dentro de `Restaurante`, para administrar colecciones dinámicas de objetos que crecen y cambian durante la ejecución.
* **Tupla (`tuple`):** utilizada en `OPCIONES_MENU` dentro de `main.py`, para representar las once opciones del menú principal como información estable.
* **Diccionario (`dict`):** utilizado en la variable `acciones` dentro de `main()`, asociando cada opción del menú con la función que la resuelve, y también como estructura intermedia compatible con JSON en `to_dict()` y `json.load()`/`json.dump()` para la persistencia de las tres colecciones.
* **Conjunto (`set`):** utilizado en el método `obtener_categorias()` de `Restaurante`, para obtener y presentar las categorías de productos registrados sin elementos duplicados.

---

## Principios SOLID Aplicados

* **S — Responsabilidad Única (Single Responsibility Principle):** cada archivo cumple un único propósito. Las clases en `modelos/` representan y validan datos (incluida la nueva clase `Venta`), `servicios/restaurante.py` gestiona las colecciones, las reglas de negocio y la operación de venta, `servicios/archivo_servicio.py` se encarga exclusivamente de la persistencia de las tres colecciones en JSON, y `main.py` actúa como interfaz de usuario en consola y coordinador del flujo.
* **O — Abierto/Cerrado (Open/Closed Principle):** se incorporó la operación de venta y la nueva entidad `Venta` sin necesidad de alterar la lógica interna ya existente de `Producto` o `Usuario`; `ArchivoServicio` se extendió para manejar una tercera colección sin modificar su forma de leer y escribir productos.
* **D — Inversión de Dependencias (aplicada al diseño):** `main.py` no manipula directamente las listas internas del servicio ni accede a los archivos JSON; depende únicamente de los métodos públicos que exponen `Restaurante` y `ArchivoServicio`, manteniendo desacoplada la interfaz de consola tanto de la lógica de negocio como de la persistencia.

---

## Reflexión

Modelar la venta como una clase propia (`Venta`), en lugar de simplemente restar stock y guardar un registro suelto, permite representar de forma explícita la relación entre `Usuario` y `Producto`, mantener trazabilidad de cada operación y consultarla más adelante sin ambigüedades. Separar la persistencia en `ArchivoServicio` de las reglas de negocio en `Restaurante` demuestra su valor especialmente cuando una sola acción del usuario (una venta) afecta a más de una colección: el servicio de negocio simplemente ejecuta la operación completa en memoria, y es `main.py`, como coordinador, quien decide qué archivos actualizar después. Validar exhaustivamente antes de modificar cualquier dato (existencia de usuario, existencia de producto, cantidad válida y stock suficiente) evita que el sistema quede en un estado inconsistente, un principio que se vuelve más importante a medida que las colecciones se relacionan entre sí.