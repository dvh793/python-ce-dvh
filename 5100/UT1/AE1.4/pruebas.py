"""Pruebas manuales de gestor_poo.py (UT1 · AE1.3)."""

from gestor_poo import Cliente, GestorClientes, Pedido

gestor = GestorClientes()
gestor.alta("ana pérez", "Ana@Correo.ES")
luis = gestor.alta("Luis Yeray", "luis@correo.es")
gestor.registrar_pedido("luis@correo.es", 600, "placas")
gestor.registrar_pedido("luis@correo.es", 400.5)
carla = Cliente.desde_linea("Carla Díaz;carla@correo.es")

# --- errores provocados y capturados ---
try:
    gestor.alta("Otra Ana", "ana@correo.es")
except ValueError as err:
    print("Error (correo repetido):", err)
try:
    gestor.alta("Pepe", "pepe-sin-arroba.es")
except ValueError as err:
    print("Error (correo inválido):", err)
try:
    gestor.registrar_pedido("luis@correo.es", -50)
except ValueError as err:
    print("Error (importe no válido):", err)

# --- listado ---
print(len(gestor.clientes), gestor.buscar("LUIS@correo.es") is luis)
for c in gestor.listar():
    print(c)
print(carla, "|", carla.pedidos)

# --- ampliación: conceptos y pedidos de un cliente ---
for i, pedido in enumerate(luis.pedidos, start=1):
    print(f"{i:>3}. {pedido}")

print(gestor.baja("ana@correo.es"), gestor.baja("nadie@correo.es"), len(gestor.clientes))

# --- comprobaciones automáticas ---
assert len(luis.pedidos) == 2, "luis debería tener 2 pedidos"
assert luis.gasto_total() == 1070.54, f"gasto de luis: {luis.gasto_total()}"
assert Cliente.categoria(luis.gasto_total()) == "oro", "luis debería ser oro"
assert Cliente.categoria(carla.gasto_total()) == "bronce", "carla debería ser bronce"
assert carla.nombre == "Carla Díaz" and carla.correo == "carla@correo.es"
assert gestor.buscar("ana@correo.es") is None, "ana sigue encontrándose tras la baja"
assert len(gestor.clientes) == 1, "la baja no ha reducido el gestor"
# ampliación
assert luis.pedidos[0].concepto == "placas"
assert luis.pedidos[1].concepto == "varios", "el concepto por defecto debería ser 'varios'"
assert luis.pedido_mayor() == 642.0, f"pedido mayor con IGIC: {luis.pedido_mayor()}"
assert Pedido(100).total() == 107.0
# errores
for nombre, correo in [("Otro Luis", "LUIS@correo.es"), ("Pepe", "pepe@sinpunto")]:
    try:
        gestor.alta(nombre, correo)
        raise AssertionError(f"{correo!r} debería dar ValueError")
    except ValueError:
        pass
try:
    Pedido(0)
    raise AssertionError("un importe 0 debería dar ValueError")
except ValueError:
    pass
print("todas las comprobaciones pasan")