"""Gestor de clientes de Alisios Renovables, S.L. — versión POO.

Ampliación: cada pedido guarda un concepto (clase Pedido) y el menú
incluye la opción 6, «Ver pedidos de un cliente».
Mejora: la opción 4 muestra el pedido mayor con IGIC.
"""
class Pedido:
    IGIC = 0.07
    def __init__(self, importe: float, concepto: str = "varios"):
        if not isinstance(importe, (int, float)) or importe <= 0:
            raise ValueError(f"Importe no válido: {importe!r}")
        self.importe = float(importe)
        self.concepto = concepto.strip() or "varios"

    def total(self) -> float:
        """Importe con IGIC, redondeado a céntimos."""
        return round(self.importe * (1 + Pedido.IGIC), 2)

    def __str__(self) -> str:
        return f"{self.concepto:<25} {self.importe:>10.2f} €  (con IGIC: {self.total():.2f} €)"


class Cliente:
    def __init__(self,nombre: str, correo: str):
        nombre = nombre.strip()
        correo = correo.strip().lower()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
        if not self.es_correo_valido(correo):
            raise ValueError(f"Correo no válido: {correo!r}")
        self.nombre = nombre.title()
        self.correo = correo
        self.pedidos: list[Pedido] = []

    def registrar_pedido(self, pedido: Pedido) -> None:
        self.pedidos.append(pedido)

    def gasto_total(self) -> float:
        """Suma de los pedidos del cliente con IGIC, redondeada a céntimos."""
        return round(sum(p.importe for p in self.pedidos) * (1 + Pedido.IGIC), 2)

    # Mejora respecto a gestor_v0.py: el pedido mayor se muestra con IGIC,
    # coherente con gasto_total(), que también lo incluye.
    def pedido_mayor(self) -> float:
        """Importe con IGIC del mayor pedido (0 si no hay pedidos)."""
        return max((p.total() for p in self.pedidos), default=0.0)
    
    @staticmethod
    def es_correo_valido(correo: str) -> bool:
        """Un @, usuario no vacío y un punto en el dominio."""
        if correo.count("@") != 1:
            return False
        usuario, dominio = correo.split("@")
        return bool(usuario) and "." in dominio

    @staticmethod
    def categoria(gasto: float) -> str:
        """oro >= 1000, plata >= 500, bronce el resto."""
        if gasto >= 1000:
            return "oro"
        if gasto >= 500:
            return "plata"
        return "bronce"

    @classmethod
    def desde_linea(cls, linea: str) -> "Cliente":
        """Crea un cliente a partir de 'Nombre;correo'."""
        nombre, correo, = linea.split(";")
        return cls(nombre, correo)

    def __str__(self) -> str:
        gasto = self.gasto_total()
        return (f"{self.nombre:<20} {self.correo:<25} {len(self.pedidos):>3} pedidos "
                f"{gasto:>10.2f} €  {Cliente.categoria(gasto)}")


class GestorClientes:
    def __init__(self):
        self.clientes = {}

    def alta(self, nombre: str, correo: str) -> Cliente:
        cliente = Cliente(nombre, correo)
        if cliente.correo in self.clientes:
            raise ValueError(f"Ya existe un cliente con el correo {cliente.correo}")
        self.clientes[cliente.correo] = cliente
        return cliente

    def baja(self, correo: str) -> bool:
        return self.clientes.pop(correo.strip().lower(), None) is not None

    def buscar(self, correo: str) -> Cliente | None:
        return self.clientes.get(correo.strip().lower())

    def registrar_pedido(self, correo: str, importe: float, concepto: str = "varios") -> Pedido:
        cliente = self.buscar(correo)
        if cliente is None:
            raise ValueError(f"No existe ningún cliente con el correo {correo}")
        pedido = Pedido(importe, concepto)
        cliente.registrar_pedido(pedido)
        return pedido
        
    def listar(self) -> list[Cliente]:
        return sorted(self.clientes.values(), key=lambda c: c.gasto_total(), reverse=True)

    @classmethod
    def con_datos_de_ejemplo(cls) -> "GestorClientes":
        """Crea un gestor con unos clientes para no empezar vacío."""
        gestor = cls()
        gestor.alta("Ana Pérez", "ana@correo.es")
        gestor.registrar_pedido("ana@correo.es", 120.0)
        gestor.registrar_pedido("ana@correo.es", 80.5)
        gestor.alta("Hotel Teide Mar", "compras@teidemar.es")
        gestor.registrar_pedido("compras@teidemar.es", 950.0)
        gestor.registrar_pedido("compras@teidemar.es", 310.0)
        gestor.alta("Bodegas Tacoronte", "info@bodegastacoronte.es")
        return gestor

class Contacto:

    def __init__(self,nombre: str, telefono: str, cargo: str = ""):
        nombre = nombre.strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
        telefono = telefono.strip()
        if not telefono:
            raise ValueError("El telefono no puede estar vacío")
        self.nombre = nombre.title()
        self.telefono =  telefono
        self.cargo = cargo

    @staticmethod
    def telefono_valido(t):
        if len(t) != 9:
            return False
        return True

    def __str__(self):
        pass

    def __repr__(self):
        pass

    

def menu(gestor: GestorClientes) -> None:
    opciones = {"1": "Alta de cliente", "2": "Baja de cliente", "3": "Registrar pedido",
            "4": "Consultar cliente", "5": "Listar clientes",
            "6": "Ver pedidos de un cliente", "0": "Salir"}
    while True:
        print("\nGESTOR DE CLIENTES · Alisios Renovables")
        for clave, texto in opciones.items():
            print(f"  {clave}. {texto}")
        opcion = input("Opción: ").strip()

        if opcion == "0":
            print("Hasta luego.")
            break
        elif opcion == "1":
            nombre = input("  Nombre: ")
            correo = input("  Correo: ")
            try:
                gestor.alta(nombre, correo)
                print("  Alta correcta.")
            except ValueError as e:
                print(f"  No se pudo dar de alta: {e}")
        elif opcion == "2":
            print("  Baja correcta." if gestor.baja(input("  Correo: ")) else "  No existe ese cliente.")
        elif opcion == "3":
            correo = input("  Correo: ")
            if gestor.buscar(correo) is None:
                print("  No existe ese cliente.")
            else:
                importe = pedir_importe()
                concepto = input("  Concepto (Enter = varios): ")
                gestor.registrar_pedido(correo, importe, concepto)
                print("  Pedido registrado.")
        elif opcion == "4":
            cliente = gestor.buscar(input("  Correo: "))
            if cliente is None:
                print("  No existe ese cliente.")
            else:
                gasto = cliente.gasto_total()
                print(f"  {cliente.nombre} · {len(cliente.pedidos)} pedidos · "
                      f"gasto {gasto:.2f} € (mayor: {cliente.pedido_mayor():.2f} €) · "
                      f"{Cliente.categoria(gasto)}")
        elif opcion == "5":
            clientes = gestor.listar()
            if not clientes:
                print("  (sin clientes)")
            for cliente in clientes:
                print(f"  {cliente}")
        elif opcion == "6":
            cliente = gestor.buscar(input("  Correo: "))
            if cliente is None:
                print("  No existe ese cliente.")
            elif not cliente.pedidos:
                print(f"  {cliente.nombre} no tiene pedidos.")
            else:
                print(f"  Pedidos de {cliente.nombre}:")
                for i, pedido in enumerate(cliente.pedidos, start=1):
                    print(f"  {i:>3}. {pedido}")
        else:
            print("  Opción no válida.")

def pedir_importe() -> float:
        """Pide un importe hasta que sea un número positivo."""
        while True:
            try:
                importe = float(input("  Importe (€): ").replace(",", "."))
                if importe > 0:
                    return importe
            except ValueError:
                pass
            print("  Importe no válido.")


if __name__ == "__main__":
    menu(GestorClientes.con_datos_de_ejemplo())