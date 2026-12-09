# AE1.4 · Gestor de clientes POO (ampliación)

Gestor de clientes de Alisios Renovables, S.L. Amplía la versión anterior con:

- NIF obligatorio y único por cliente.
- Contactos asociados a cada cliente (clase nueva `Contacto`).
- Búsqueda por nombre, listado ordenado por nombre o por gasto, y estadísticas.

# Decisiones

- Correo como clave del diccionario: el correo es único, así que es la forma más sencilla de buscar un cliente y de saber si ya existe.
- Cada clase hace una cosa: Cliente gestiona sus datos, GestorClientes gestiona la lista de clientes y el menú es lo único que muestra y pide datos.
- Los datos se normalizan al crearlos (mayúsculas, minúsculas, sin espacios), para que no se cuele un correo o un NIF repetido escrito de otra forma.
- Los errores se lanzan con ValueError y el menú se encarga de mostrarlos.
- eliminar_contacto devuelve True/False: que un contacto no exista no es un error.
- El IGIC está en Pedido: cada pedido calcula su propio total.
- El menú va bajo if __name__ == "__main__": para poder importar el archivo sin que se ejecute.
- anadir en GestorClientes: alta crea el cliente a partir de nombre, correo y NIF, pero los clientes creados con desde_linea ya existen y hay que meterlos en el gestor. anadir recibe un cliente ya creado y comprueba que el correo y el NIF no estén repetidos; alta lo usa también, así las comprobaciones están en un solo sitio.

# Diagrama de clases

![Diagrama de clases](diagrama.png)