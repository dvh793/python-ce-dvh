# crear_datos.py  -  ANE1.3 · crea los ficheros de entrada en la carpeta entrada/
# Ejecútalo una vez, desde la raíz del repositorio:  python 5101/UT1/ANE1.3/crear_datos.py
import json
import shutil
from pathlib import Path

import pandas as pd

PAQUETE = Path("datos")  # paquete de datos, en la raíz del repositorio
entrada = Path("5101/UT1/ANE1.3/entrada")
entrada.mkdir(exist_ok=True)

# 1. Clientes exportados por el ERP: se copia el fichero del paquete de datos
shutil.copy(PAQUETE / "alisios/sucio/clientes.csv", entrada / "clientes.csv")

# 2. Accesos por los tornos: dos líneas de título, tabulador y fechas a la española
lineas = ["Accesos a los polideportivos municipales", "Exportado el 15/04/2026",
          "centro\tfecha_hora\tentradas"]
filas = [("TOS", "01/04/2026 18:00", 142), ("OFR", "01/04/2026 18:00", 96),
         ("TOS", "02/04/2026 18:00", 151), ("OFR", "02/04/2026 18:00", 88),
         ("TOS", "03/04/2026 18:00", 160), ("OFR", "03/04/2026 18:00", 101),
         ("TOS", "04/04/2026 18:00", 175), ("OFR", "04/04/2026 18:00", 110),
         ("TOS", "14/04/2026 18:00", 149), ("OFR", "14/04/2026 18:00", 93)]
lineas += [f"{c}\t{f}\t{e}" for c, f, e in filas]
(entrada / "accesos.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")

# 3. Libro de reservas: portada, hoja con tres filas de título y hoja de pistas
reservas = pd.DataFrame({
    "reserva_id": [1, 2, 3, 4, 5, 6, 7, 8],
    "pista": ["P1", "P2", "P1", "P3", "P2", "P1", "P3", "P2"],
    "fecha": ["2026-04-01", "2026-04-01", "2026-04-02", "2026-04-02",
              "2026-04-03", "2026-04-03", "2026-04-04", "2026-04-04"],
    "usuario_id": [17, 4, 22, 9, 17, 31, 4, 12],
    "estado": ["confirmada", "cancelada", "confirmada", "pendiente",
               "confirmada", "confirmada", "cancelada", "confirmada"],
    "importe": [12.0, 12.0, 15.0, 9.5, 12.0, 15.0, 9.5, 12.0],
})
pistas = pd.DataFrame({"pista": ["P1", "P2", "P3"], "tipo": ["pádel", "pádel", "tenis"]})
with pd.ExcelWriter(entrada / "reservas.xlsx") as xw:
    pd.DataFrame({"Deportes municipales": ["Reservas de abril de 2026", "Uso interno"]}).to_excel(
        xw, sheet_name="Portada", index=False)
    titulo = pd.DataFrame([["Registro de reservas"], ["Abril de 2026"]])
    titulo.to_excel(xw, sheet_name="Reservas", index=False, header=False)
    reservas.to_excel(xw, sheet_name="Reservas", index=False, startrow=3)
    pistas.to_excel(xw, sheet_name="Pistas", index=False)

# 4. Averías de la aplicación de mantenimiento: JSON con el responsable anidado
averias = [
    {"id": 1, "centro": "TOS", "abierta": "2026-04-02", "coste": 85.0,
     "responsable": {"nombre": "Iballa Pérez", "servicio": "Mantenimiento"}},
    {"id": 2, "centro": "OFR", "abierta": "2026-04-02", "coste": 40.5,
     "responsable": {"nombre": "Óscar León", "servicio": "Limpieza"}},
    {"id": 3, "centro": "TOS", "abierta": "2026-04-06", "coste": 230.0,
     "responsable": {"nombre": "Iballa Pérez", "servicio": "Mantenimiento"}},
    {"id": 4, "centro": "ANA", "abierta": "2026-04-08", "coste": 62.0,
     "responsable": {"nombre": "Óscar León", "servicio": "Limpieza"}},
]
texto = json.dumps(averias, ensure_ascii=False, indent=2)
(entrada / "averias.json").write_text(texto, encoding="utf-8")

print("Ficheros creados en entrada:", sorted(p.name for p in entrada.iterdir()))
