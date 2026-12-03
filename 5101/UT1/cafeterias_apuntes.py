"""
EJERCICIO: CADENA DE CAFETERÍAS (NumPy + pandas)
=================================================

Chuleta rápida de lo que se practica aquí:

  NumPy
  -----
  np.array(lista)          -> crea un array a partir de una lista (de listas = 2D)
  arr.shape / arr.dtype    -> forma (filas, columnas) y tipo de los elementos
  arr[fila, col]           -> un único valor
  arr[f1:f2, c1:c2]        -> bloque (el final del corte NO se incluye)
  arr.sum(axis=1)          -> suma por FILAS   (un resultado por fila)
  arr.mean(axis=0)         -> media por COLUMNAS (un resultado por columna)
  arr.reshape(-1, 1)       -> convierte un vector en columna, para broadcasting por filas
  arr < 32                 -> máscara booleana (True/False por celda)
  mascara.sum()            -> cuenta los True (True vale 1, False vale 0)

  pandas
  ------
  pd.Series(valores, index=etiquetas)
  s.loc["etiqueta"]        -> acceso por ETIQUETA
  s.iloc[posicion]         -> acceso por POSICIÓN (empieza en 0)
  s.value_counts()         -> cuántas veces aparece cada valor
  pd.DataFrame(dict)       -> cada clave del diccionario es una columna
  df.head(n) / df.tail(n)  -> primeras / últimas n filas
  df["nueva"] = ...        -> añadir columna calculada
  df.loc[filtro, columnas] -> filtrar filas y elegir columnas a la vez
  (cond1) & (cond2)        -> Y lógico entre condiciones (paréntesis OBLIGATORIOS)
  df.sort_values(col, ascending=False) -> ordenar de mayor a menor
  pd.read_csv(..., parse_dates=["fecha"]) -> cargar CSV y convertir fecha
  serie.between(a, b)      -> a <= valor <= b (incluye los extremos)
  serie.isin([...])        -> el valor está en la lista
  df.copy()                -> copia independiente (evita SettingWithCopyWarning)
  df.nlargest(n, col)      -> las n filas con mayor valor en col
"""

import numpy as np
import pandas as pd

# =============================================================================
# APARTADO 1 — Crear un array 2D y seleccionar datos
# =============================================================================
# Tres locales (filas): CEN, PLA, UNI. Cuatro días (columnas): lunes a jueves.
#
#            lun  mar  mié  jue      <- columnas: índices 0, 1, 2, 3
#   CEN 0  [410, 455, 390, 470]
#   PLA 1  [320, 360, 300, 385]
#   UNI 2  [520, 540, 505, 560]
#   ^ filas: índices 0, 1, 2

ventas_dias = [
    [410, 455, 390, 470],
    [320, 360, 300, 385],
    [520, 540, 505, 560],
]

# 1.1 Crear el array y ver su forma y tipo.
#     shape -> (3, 4): 3 filas (locales) y 4 columnas (días).
#     dtype -> int64: todos los valores son enteros.
ventas = np.array(ventas_dias)
print(f"1.1 Forma: {ventas.shape} | tipo: {ventas.dtype}")

# 1.2 Un único valor: PLA (fila 1) el jueves (columna 3).
#     Con arr[fila, columna] obtienes un número, no un array.
ventas_pla_jueves = ventas[1, 3]
print(f"1.2 PLA el jueves: {ventas_pla_jueves}")

# 1.3 Un bloque en un solo corte: PLA y UNI (filas 1 y 2), lunes a miércoles (columnas 0, 1 y 2).
#     OJO: en los cortes el final NO se incluye.
#       filas 1:3    -> 1 y 2
#       columnas 0:3 -> 0, 1 y 2
#     El resultado sigue siendo 2D (2 filas x 3 columnas).
ventas_semanal = ventas[1:3, 0:3]
print("1.3 PLA y UNI, lunes a miércoles:")
print(ventas_semanal)

mesas = [12, 10, 16]
locales = ["CEN", "PLA", "UNI"]
dias = ["lunes", "martes", "miércoles", "jueves"]

# =============================================================================
# APARTADO 2 — Agregaciones por eje, broadcasting y máscaras
# =============================================================================
# CLAVE DEL axis:
#   axis=1 -> recorre las columnas de cada fila    -> un resultado POR FILA    (por local)
#   axis=0 -> recorre las filas de cada columna    -> un resultado POR COLUMNA (por día)
# Truco: el axis que pones es la dimensión que "desaparece".

# 2.1 Total por local -> suma de cada fila -> axis=1 -> 3 valores.
#     zip() empareja cada nombre con su valor para mostrarlos juntos.
ventas_total = ventas.sum(axis=1)
print("2.1 Total por local:")
for local, total in zip(locales, ventas_total):
    print(local, total)

# 2.2 Media por día -> media de cada columna -> axis=0 -> 4 valores.
media_ventas = ventas.mean(axis=0).round(2)
print("2.2 Media por día:")
for dia, media in zip(dias, media_ventas):
    print(dia, media)

# 2.3 Broadcasting: dividir cada FILA por las mesas de su local.
#     ventas tiene forma (3, 4) y mesas_arr tiene forma (3,).
#     Si divides tal cual, NumPy alinea por la derecha (4 frente a 3) y da error.
#     Con reshape(-1, 1) mesas_arr pasa a ser una columna (3, 1), y NumPy la
#     "estira" a lo ancho: cada fila se divide por su número de mesas.
#
#       [[410 455 390 470]     [[12]
#        [320 360 300 385]  /   [10]   -> cada fila entre su valor
#        [520 540 505 560]]     [16]]
#
#     reshape(-1, 1): el -1 significa "calcula tú cuántas filas", y el 1 es "una columna".
mesas_arr = np.array(mesas)
euros_mesa = ventas / mesas_arr.reshape(-1, 1)
print("2.3 Euros por mesa:")
print(euros_mesa.round(2))

# 2.4 Máscara booleana: compara cada celda y devuelve True o False.
#     .sum() cuenta los True, porque True vale 1 y False vale 0.
#     "estrictamente inferior" -> se usa <, no <=.
mascara = euros_mesa < 32
print("2.4 Máscara (< 32 €/mesa):")
print(mascara)
print(f"Celdas que cumplen: {mascara.sum()}")

# =============================================================================
# APARTADO 3 — Series: índice con etiquetas, loc / iloc, value_counts
# =============================================================================
# Una Series es como un array 1D con etiquetas (el índice).

codigos = ["CEN", "PLA", "UNI", "AER", "MUE", "PAR"]
estados = ["abierto", "reforma", "abierto", "cerrado", "reforma", "abierto"]

# 3.1 Crear la Series: valores = estados, índice = códigos de local.
estados_local = pd.Series(estados, index=codigos)
print("3.1 Estados por local:")
print(estados_local)

# 3.2 loc frente a iloc (pregunta típica de examen):
#     .loc["MUE"] -> por ETIQUETA (el nombre del índice)
#     .iloc[2]    -> por POSICIÓN (0, 1, 2... "el tercero" es la posición 2)
#     Dentro del f-string se usan comillas simples ('MUE') para no chocar con las dobles.
print(f"3.2 MUE: {estados_local.loc['MUE']} | tercer local: {estados_local.iloc[2]}")

# 3.3 value_counts(): cuenta cuántas veces aparece cada valor, ordenado de mayor a menor.
print("3.3 Locales por estado:")
print(estados_local.value_counts())

# =============================================================================
# APARTADO 4 — DataFrame: columnas calculadas, filtros y ordenación
# =============================================================================
inventario = {
    "local": ["CEN", "PLA", "UNI", "AER", "MUE", "PAR"],
    "zona": ["centro", "costa", "centro", "costa", "costa", "centro"],
    "mesas": [12, 10, 16, 14, 10, 9],
    "ventas": [455, 379, 540, 610, 401, 330],
}

# 4.1 DataFrame desde un diccionario: cada clave es una columna y cada lista, sus valores.
df = pd.DataFrame(inventario)
print("4.1 Dos primeras filas:")
print(df.head(2))

# 4.2 Columna calculada: la operación se hace fila a fila automáticamente (vectorizada).
#     No se redondea porque redondear antes de ordenar podría crear empates falsos.
df["por_mesa"] = df.ventas / df.mesas
print("4.2 Columna por_mesa añadida:")
print(df)

# 4.3 Filtrar + elegir columnas + ordenar.
#     df.loc[FILAS, COLUMNAS]
#       FILAS    -> máscara booleana con dos condiciones unidas con &
#       COLUMNAS -> lista con los nombres que queremos ver
#     IMPORTANTE:
#       - En pandas se usa & (y), | (o), ~ (no). NO and / or / not.
#       - Cada condición va entre paréntesis, porque & tiene más prioridad que >= y ==.
#       - "al menos 380" -> >= 380.
costa_380 = df.loc[
    (df.ventas >= 380) & (df.zona == "costa"),
    ["local", "ventas", "por_mesa"],
].sort_values("por_mesa", ascending=False)
print("4.3 Costa con ventas >= 380:")
print(costa_380)

# =============================================================================
# APARTADO 5 — CSV, fechas, filtrado por ventana y top N
# =============================================================================

# 5.1 Cargar el CSV convirtiendo la fecha al leerlo.
#     Sin parse_dates, la fecha se lee como texto (dtype object).
#     Con parse_dates=["fecha"] se convierte a datetime64[ns].
#     Alternativa equivalente tras cargar: df["fecha"] = pd.to_datetime(df["fecha"])
df = pd.read_csv("ventas.csv", parse_dates=["fecha"])
print(f"5.1 Dimensiones: {df.shape} | tipo de fecha: {df.fecha.dtype}")
# Resultado: (12, 4) | datetime64 ([ns] o [us] según la versión de pandas)
# La columna ventas sale como float64 por los decimales (455.5, 399.5).

# 5.2 Tres condiciones a la vez:
#     - between(a, b) -> incluye los dos extremos (1 y 20 de febrero entran).
#       Si las fechas llevaran hora, el día 20 a las 10:00 quedaría fuera;
#       en ese caso usa .dt.normalize().between(...)
#     - isin([...])   -> equivale a (local == "CEN") | (local == "PLA")
#     - >= 400        -> "al menos 400"
en_ventana = df["fecha"].between("2026-02-01", "2026-02-20")
local_ok = df["local"].isin(["CEN", "PLA"])
ventas_ok = df["ventas"] >= 400

df_febrero = df[en_ventana & local_ok & ventas_ok]
print("5.2 Selección:")
print(df_febrero)
# Resultado: 5 filas -> 01-02 CEN, 06-02 CEN, 11-02 PLA, 17-02 CEN, 20-02 PLA
# Qué queda fuera y por qué (el CSV está pensado para probar los límites):
#   - 31-01 y 23-02 -> fuera de la ventana (el 01-02 y el 20-02 sí entran: extremos incluidos)
#   - PLA 385 y PLA 399.5 -> no llegan a 400
#   - UNI y AER -> no son CEN ni PLA

# 5.3 ¿Por qué .copy()?
#     df_febrero es una porción de df. Si le añades una columna directamente,
#     pandas lanza SettingWithCopyWarning porque no sabe si quieres modificar
#     el original. Con .copy() trabajas sobre una tabla independiente.
#
#     nlargest(2, "por_mesa") -> las 2 filas con mayor por_mesa, ya ordenadas de mayor a menor.
#     Equivale a: .sort_values("por_mesa", ascending=False).head(2)
#     El [[...]] final selecciona solo esas columnas (doble corchete = lista de columnas).
df_copy = df_febrero.copy()
df_copy["por_mesa"] = df_copy["ventas"] / df_copy["mesas"]
print("5.3 Las dos de mayor ventas por mesa:")
print(df_copy.nlargest(2, "por_mesa")[["fecha", "local", "por_mesa"]])
# Resultado: 11-02 PLA 42.0 | 20-02 PLA 40.2

# =============================================================================
# APARTADO 6 — Interpretación (respuestas razonadas)
# =============================================================================
# 6.1
# - 2.1 (suma por filas, axis=1): lo que vende cada local en los 4 días
#   (UNI 2125, CEN 1725, PLA 1365).
# - 2.2 (media por columnas, axis=0): lo que vende de media un local cada día
#   (el jueves es el mejor y el miércoles el peor).
# - Comparar por mesa es útil porque UNI vende más, pero tiene 16 mesas, así que
#   por mesa rinde menos que CEN. El total solo dice quién es más grande, no quién
#   aprovecha mejor sus mesas.
#
# 6.2
# - No coinciden: la venta más alta es de CEN el 2026-02-17 (470 €), pero entre
#   12 mesas salen 39,17 €/mesa. La de más euros por mesa es de PLA el 2026-02-11
#   (420 € / 10 mesas = 42 €/mesa).
# - PLA vende menos, pero tiene menos mesas y les saca más partido.
