"""Gestor de clientes de Alisios Renovables, S.L. — versión POO.

Ampliación: cada pedido guarda un concepto (clase Pedido) y el menú
incluye la opción 6, «Ver pedidos de un cliente».
Mejora: la opción 4 muestra el pedido mayor con IGIC.
"""
from operator import attrgetter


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
    def __init__(self,nombre: str, correo: str, nif: str):
        nombre = nombre.strip()
        correo = correo.strip().lower()
        nif = nif.replace(" ", "").upper()
        
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
        if not self.es_correo_valido(correo):
            raise ValueError(f"Correo no válido: {correo!r}")
        if not self.nif_valido(nif):
            raise ValueError(f"NIF no válido: {nif!r}")
        
        self.nombre = nombre.title()
        self.correo = correo
        self.nif = nif
        self.pedidos: list[Pedido] = []
        self.contactos: list[Contacto] = []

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
    
    def anadir_contacto(self, contacto: "Contacto") -> None:
        self.contactos.append(contacto)
    
    def eliminar_contacto(self, nombre: str) -> bool:
        nombre = nombre.strip().title()
        for contacto in self.contactos:
            if contacto.nombre == nombre:
                self.contactos.remove(contacto)
                return True
        return False
    
    @staticmethod
    def es_correo_valido(correo: str) -> bool:
        """Un @, usuario no vacío y un punto en el dominio."""
        if correo.count("@") != 1:
            return False
        usuario, dominio = correo.split("@")
        return bool(usuario) and "." in dominio
    
    @staticmethod
    def nif_valido(doc) -> bool:
        if not isinstance(doc, str):
            return False
        doc = doc.strip().upper()
        if len(doc) != 9:
            return False

        digitos = "0123456789"
        letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        # NIF: 8 dígitos + letra
        if all(c in digitos for c in doc[:8]) and doc[8] in letras:
            return True

        # CIF: letra + 7 dígitos + carácter de control (dígito o letra)
        if doc[0] in letras and all(c in digitos for c in doc[1:8]) and doc[8] in digitos + letras:
            return True

        return False
        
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
        """Crea un cliente a partir de 'nombre;correo;nif;importe;importe…'."""
        nombre, correo, nif, *importes = linea.split(";")
        cliente = cls(nombre, correo, nif)
        for importe in importes:
            cliente.registrar_pedido(Pedido(float(importe)))
        return cliente

    def __str__(self) -> str:
        gasto = self.gasto_total()
        return (f"{self.nombre:<20} {self.correo:<25} {self.nif:<10} {len(self.pedidos):>3} pedidos "
                f"{gasto:>10.2f} €  {Cliente.categoria(gasto)}")


class GestorClientes:
    def __init__(self):
        self.clientes = {}
        
    def anadir(self, cliente: Cliente) -> Cliente:
        if cliente.correo in self.clientes:
            raise ValueError(f"Ya existe un cliente con el correo {cliente.correo}")
        for otro in self.clientes.values():
            if otro.nif == cliente.nif:
                raise ValueError(f"Ya existe un cliente con el NIF {cliente.nif}")
        self.clientes[cliente.correo] = cliente
        return cliente
    
    def alta(self, nombre: str, correo: str, nif: str) -> Cliente:
        return self.anadir(Cliente(nombre, correo, nif))

    def baja(self, correo: str) -> bool:
        return self.clientes.pop(correo.strip().lower(), None) is not None

    def buscar(self, correo: str) -> Cliente | None:
        return self.clientes.get(correo.strip().lower())
    
    def buscar_por_nombre(self, nombre: str) -> list[Cliente]:
        texto = nombre.strip().lower()
        clientes = []
        for cliente in self.clientes.values():
            nombre_cliente = cliente.nombre.lower()
            if texto in nombre_cliente:
                clientes.append(cliente)
        return clientes
    

    def registrar_pedido(self, correo: str, importe: float, concepto: str = "varios") -> Pedido:
        cliente = self.buscar(correo)
        if cliente is None:
            raise ValueError(f"No existe ningún cliente con el correo {correo}")
        pedido = Pedido(importe, concepto)
        cliente.registrar_pedido(pedido)
        return pedido
        
    def listar(self, orden: str = "nombre") -> list[Cliente]:
        if orden == "nombre":
            return sorted(self.clientes.values(), key=attrgetter("nombre"))
        elif orden == "gasto":
            return sorted(self.clientes.values(), key=Cliente.gasto_total, reverse=True)
        else:
            raise ValueError(f"Orden no válido: {orden!r}")
        
    def estadisticas(self) -> dict:
        clientes = list(self.clientes.values())
        total = len(clientes)

        # Gasto medio
        gasto_medio = 0.0
        if total > 0:
            suma = 0.0
            for cliente in clientes:
                suma += cliente.gasto_total()
            gasto_medio = suma / total

        # Cliente con más pedidos
        max_pedidos = -1
        mas_pedidos = ""
        for cliente in clientes:
            if len(cliente.pedidos) > max_pedidos:
                max_pedidos = len(cliente.pedidos)
                mas_pedidos = cliente.nombre

        # Clientes por categoría
        categorias = {}
        for cliente in clientes:
            cat = Cliente.categoria(cliente.gasto_total())
            if cat in categorias:
                categorias[cat] += 1
            else:
                categorias[cat] = 1

        return {
            "clientes": total,
            "gasto_medio": gasto_medio,
            "mas_pedidos": mas_pedidos,
            "categorias": categorias,
        }
        
        
        
    @classmethod
    def con_datos_de_ejemplo(cls) -> "GestorClientes":
        """Crea un gestor con unos clientes para no empezar vacío."""
        gestor = cls()
        gestor.alta("Ana Pérez", "ana@correo.es", "12345678Z")
        gestor.registrar_pedido("ana@correo.es", 120.0)
        gestor.registrar_pedido("ana@correo.es", 80.5)
        gestor.alta("Hotel Teide Mar", "compras@teidemar.es", "B12345674")
        gestor.registrar_pedido("compras@teidemar.es", 950.0)
        gestor.registrar_pedido("compras@teidemar.es", 310.0)
        gestor.alta("Bodegas Tacoronte", "info@bodegastacoronte.es", "B87654321")
        return gestor

class Contacto:

    def __init__(self,nombre: str, telefono: str, cargo: str = ""):
        nombre = nombre.strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
        telefono = telefono.replace(" ", "")
        if not Contacto.telefono_valido(telefono):
            raise ValueError("El teléfono no es válido")

        self.nombre = nombre.title()
        self.telefono =  telefono
        self.cargo = cargo

    @staticmethod
    def telefono_valido(t) -> bool:
        if not isinstance(t, str):
            return False
        if t.startswith("+34"):
            t = t[3:]
        return len(t) == 9 and t.isdigit()


    def __str__(self) -> str:
        return f"Contacto: {self.nombre} | {self.telefono} | {self.cargo}"

    def __repr__(self):
        return (f"Contacto(nombre={self.nombre!r}, telefono={self.telefono!r}, cargo={self.cargo!r})")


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
            nif = input("  NIF: ")
            try:
                gestor.alta(nombre, correo, nif)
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