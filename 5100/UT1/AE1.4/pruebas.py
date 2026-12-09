"""Pruebas de gestor_poo.py (UT1 · AE1.4)."""
from gestor_poo import Cliente, Contacto, GestorClientes

gestor = GestorClientes()

pepe = gestor.alta("pepe garcia", "Pepe@Pepe.ES", "12345678z")
jose = gestor.alta("Jose Lopez", "jose@joSe.es", "87654321X")
gestor.anadir(Cliente.desde_linea("Juan Martin;juan@correo.es;B12345674;300;150"))
gestor.anadir(Cliente.desde_linea("Paco Perez;paco@correo.es;11111111H;900;400"))

gestor.registrar_pedido("jose@jose.es", 600, "placas")
gestor.registrar_pedido("pepe@pepe.es", 120)
pepe.anadir_contacto(Contacto("rosa ruiz", "612 345 678", "Compras"))
jose.anadir_contacto(Contacto("manolo gil", "+34 699 111 222"))

print("Por nombre:")
for c in gestor.listar("nombre"):
    print(" ", c)
print("Por gasto:")
for c in gestor.listar("gasto"):
    print(" ", c)
print("Busqueda 'jose':", [c.nombre for c in gestor.buscar_por_nombre("jose")])
print("Estadisticas:", gestor.estadisticas())

try:
    gestor.alta("Antonio", "antonio@correo.es", "1234")
except ValueError as e:
    print("Error (NIF invalido):", e)
try:
    gestor.alta("Otro Pepe", "pepe@pepe.es", "22222222J")
except ValueError as e:
    print("Error (correo duplicado):", e)
try:
    gestor.alta("Otro Jose", "otro@correo.es", "87654321x")
except ValueError as e:
    print("Error (NIF duplicado):", e)
try:
    Contacto("Juan", "123")
except ValueError as e:
    print("Error (telefono invalido):", e)