## 1. Metodos

IGIC -> Pedido.IGIC (atributo de clase)
agenda -> GestorClientes.clientes (atributo de instancia)
es_correo_valido -> Cliente.es_correo_valido (método estático)
alta -> GestorClientes.alta (la validación, en Cliente.__init__)
baja -> GestorClientes.baja
buscar -> GestorClientes.buscar
registrar_pedido -> GestorClientes.registrar_pedido y Cliente.registrar_pedido (el importe se valida en Pedido.__init__)
gasto_total -> Cliente.gasto_total
pedido_mayor -> Cliente.pedido_mayor (ahora con IGIC)
categoria -> Cliente.categoria (método estático)
listar -> GestorClientes.listar (el formato, en Cliente.__str__)
cargar_datos_de_ejemplo -> GestorClientes.con_datos_de_ejemplo (método de clase)
pedir_importe -> ninguna (función suelta)
menu -> ninguna (función suelta, recibe el gestor)

## 2. Reflexión

-El constructor de Cliente comprueba el correo y normaliza los datos siempre, así que no puede existir un cliente con un correo inválido. 
-Los datos viven dentro de GestorClientes y menu() recibe el gestor como parámetro, de modo que ninguna otra parte del programa puede romper la forma de los registros. 
-Los datos y las operaciones van juntos: en la versión estructurada habia que buscar primero el cliente en la agenda y comprobar si existía. Ahora trabaja directamente con sus propios pedidos, sin búsquedas.

Como coste, el diseño se ha complicado. Obliga a decidir de antemano dónde va cada cosa (por ejemplo, si el IGIC pertenece a Cliente o a Pedido). Además, al usar excepciones en lugar de devolver False, el menú tiene que capturar los errores con try/except, cosa que en la versión estructurada se resolvía con un simple if.

## 3. Ampliación

Cada pedido guarda, además del importe, un concepto (si no se indica, usará por defecto "varios"). La nueva opción 6 del menú muestra los pedidos de un cliente, con su concepto, importe e importe con IGIC. Como mejora, la opción 4 muestra el pedido mayor con IGIC, coherente con el gasto total.

Se ha añadido la clase Pedido que guarda importe y concepto, valida el importe en el constructor y tiene los métodos total() (importe con IGIC) y __str__ (formato de la línea). Cliente.pedidos pasa a ser una lista de objetos Pedido. GestorClientes.registrar_pedido recibe el concepto, y el menú lo pide en la opción 3 y lo muestra en la opción 6.

Para aplicar esto mismo en la version de programacion estructurada, habria que cambiar "pedidos": [importes] por una lista de diccionarios {"importe": ..., "concepto": ...}. Eso obliga a modificar todas las funciones que recorren cliente["pedidos"] (registrar_pedido, gasto_total, pedido_mayor y listar) y a añadir la opción en menu(). En la versión con clases, el cambio queda concentrado en Pedido.