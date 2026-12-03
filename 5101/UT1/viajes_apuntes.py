"""
EJERCICIO: ESTACIONES DE BICICLETAS (NumPy + pandas)
=====================================================

Es el mismo esquema que el de las cafeterías, con un paso extra en el
apartado 5: EXPLORAR el CSV antes de tratarlo.

Chuleta de exploración de un DataFrame (apartado 5):
  df.shape                  -> (filas, columnas)
  df.columns                -> nombres de las columnas
  df.head() / df.tail()     -> primeras / últimas 5 filas
  df.dtypes                 -> tipo de cada columna
  df.isna().sum()           -> huecos (NaN) por columna
  df.describe(include="all")-> resumen estadístico (numéricas y de texto)
  pd.to_datetime(col)       -> convertir texto a fecha
"""

import numpy as np
import pandas as pd

# =============================================================================
# APARTADO 1 — Crear un array 2D y seleccionar datos
# =============================================================================
#            L    M    X    J        <- columnas: 0, 1, 2, 3
#   ESP 0  [ 84,  96,  78, 102]
#   RAM 1  [ 60,  72,  66,  81]
#   TOS 2  [110, 118, 104, 125]

viajes_dias = [
    # L   M   X   J
    [84, 96, 78, 102],    # ESP
    [60, 72, 66, 81],     # RAM
    [110, 118, 104, 125], # TOS
]
print("Apartado 1")

# 1.1 Forma (3, 4) y tipo int64.
viajes = np.array(viajes_dias)
print(f"1.1 Forma: {viajes.shape} | tipo: {viajes.dtype}")

# 1.2 RAM (fila 1) el MIÉRCOLES (columna 2: L=0, M=1, X=2, J=3).
#     Cuidado con confundir el día: X es miércoles y J es jueves.
viajes_ram_miercoles = viajes[1, 2]
print(f"1.2 RAM el miércoles: {viajes_ram_miercoles}")

# 1.3 RAM y TOS (filas 1 y 2), martes a jueves (columnas 1, 2 y 3).
#     filas 1:3 -> 1 y 2 | columnas 1:4 -> 1, 2 y 3 (el final del corte no entra).
viajes_semanal = viajes[1:3, 1:4]
print("1.3 RAM y TOS, martes a jueves:")
print(viajes_semanal)

# =============================================================================
# APARTADO 2 — Agregaciones por eje, broadcasting y máscaras
# =============================================================================
print("Apartado 2")
anclajes = [12, 10, 16]
estaciones = ["ESP", "RAM", "TOS"]
dias = ["lun", "mar", "mié", "jue"]

# 2.1 Dos resúmenes:
#     - Total por estación -> suma de cada FILA    -> axis=1 -> 3 valores
#     - Media por día      -> media de cada COLUMNA -> axis=0 -> 4 valores
#     zip() empareja cada etiqueta con su valor para identificarlos en la salida.
viajes_total = viajes.sum(axis=1)
media = viajes.mean(axis=0)

print("2.1 Total por estación:")
for estacion, total in zip(estaciones, viajes_total):
    print(estacion, total)

print("2.1 Media por día:")
for dia, m in zip(dias, media.round(2)):
    print(dia, m)

# 2.2 Broadcasting: dividir cada fila por los anclajes de su estación.
#     viajes (3, 4) / anclajes (3,) -> ERROR (NumPy alinea por la derecha: 4 frente a 3)
#     viajes (3, 4) / anclajes (3, 1) -> OK: cada fila entre su número de anclajes
#     reshape(-1, 1) convierte el vector en columna.
anclajes_arr = np.array(anclajes)
viajes_anclaje = viajes / anclajes_arr.reshape(-1, 1)
print("2.2 Viajes por anclaje (rotación):")
print(viajes_anclaje.round(2))

# 2.3 Máscara: True donde la rotación es estrictamente menor que 7 (se usa <, no <=).
#     .sum() cuenta los True.
mascara = viajes_anclaje < 7
print("2.3 Máscara (< 7 viajes/anclaje):")
print(mascara)
print(f"Celdas que cumplen: {mascara.sum()}")

# =============================================================================
# APARTADO 3 — Series: loc / iloc, value_counts
# =============================================================================
print("Apartado 3")
codigos = ["ESP", "RAM", "TOS", "WEY", "ANA", "MER"]
estados = ["activa", "mantenimiento", "activa", "cerrada", "mantenimiento", "activa"]

# 3.1 Series indexada por código de estación.
estados_estacion = pd.Series(estados, index=codigos)
print(estados_estacion)

# 3.2 .loc["ANA"] -> por etiqueta | .iloc[3] -> por posición ("la cuarta" es la posición 3).
#     Comillas simples dentro del f-string para que funcione en cualquier versión de Python.
print(f"3.2 ANA: {estados_estacion.loc['ANA']} | cuarta estación: {estados_estacion.iloc[3]}")

# 3.3 Cuántas estaciones hay en cada estado.
print(estados_estacion.value_counts())

# =============================================================================
# APARTADO 4 — DataFrame: columna calculada, filtro y ordenación
# =============================================================================
print("Apartado 4")
inventario = {
    "estacion": ["ESP", "RAM", "TOS", "WEY", "ANA", "MER"],
    "zona": ["centro", "centro", "periferia", "periferia", "centro", "centro"],
    "anclajes": [12, 10, 16, 14, 18, 11],
    "viajes": [96, 75, 118, 70, 126, 80],
}

# 4.1 Cada clave del diccionario es una columna.
df = pd.DataFrame(inventario)
print(df.head(2))

# 4.2 Columna calculada fila a fila. Sin redondear: se necesita la precisión para ordenar.
df["rotacion"] = df.viajes / df.anclajes
print(df)

# 4.3 df.loc[FILAS, COLUMNAS] + sort_values.
#     - Condiciones unidas con & y cada una entre paréntesis.
#     - "al menos 75" -> >= 75.
#     - ascending=False -> de mayor a menor.
centro_75 = df.loc[
    (df.viajes >= 75) & (df.zona == "centro"),
    ["estacion", "viajes", "rotacion"],
].sort_values("rotacion", ascending=False)
print(centro_75)

# =============================================================================
# APARTADO 5 — Explorar un CSV, fechas, ventana y top N
# =============================================================================
print("Apartado 5")

# 5.1 Cargar SIN convertir la fecha, para explorar los datos tal como vienen.
#     (Si se usara parse_dates aquí, dtypes ya mostraría la fecha convertida
#     y nos saltaríamos el paso que pide el enunciado.)
df = pd.read_csv("viajes.csv")

print(f"Tamaño: {df.shape}")               # (12, 4)
print(f"Columnas: {list(df.columns)}")     # fecha, estacion, km, anclajes
print("Primeras filas:")
print(df.head())
print("Últimas filas:")
print(df.tail())
print("Tipos:")
print(df.dtypes)                           # fecha: object (texto), km: float64 (por el 121.5)
print("Huecos por columna:")
print(df.isna().sum())                     # todo 0 -> no faltan datos
print("Resumen:")
print(df.describe(include="all"))          # include="all" añade también las columnas de texto

# Conversión de texto a fecha (object -> datetime64[ns]).
df["fecha"] = pd.to_datetime(df["fecha"])
print(f"Dimensiones: {df.shape} | tipo de fecha: {df['fecha'].dtype}")

# 5.2 Ventana del 1 al 20 de marzo + ESP o RAM + al menos 100 km.
#     Se separan las condiciones en variables para leerlo mejor; luego se combinan con &.
#     - between -> incluye los dos extremos (el 01-03 y el 20-03 entran)
#     - isin    -> estación en la lista
#     - >= 100  -> el RAM del 20-03 con 100 km entra; los de 95 y 99 no
en_ventana = df["fecha"].between("2026-03-01", "2026-03-20")
estacion_ok = df["estacion"].isin(["ESP", "RAM"])
km_ok = df["km"] >= 100

seleccion = df[en_ventana & estacion_ok & km_ok]
print(seleccion)   # 5 filas: 01-03 ESP, 06-03 ESP, 09-03 RAM, 16-03 ESP, 20-03 RAM

# 5.3 Copia para añadir columnas sin el SettingWithCopyWarning.
#     nlargest(2, col) -> las 2 mayores, ya en orden descendente.
#     [[...]] -> quedarse solo con esas columnas.
sel = seleccion.copy()
sel["rendimiento"] = sel["km"] / sel["anclajes"]
top2 = sel.nlargest(2, "rendimiento")[["fecha", "estacion", "rendimiento"]]
print(top2)        # 09-03 RAM 11.8 | 16-03 ESP 11.0
