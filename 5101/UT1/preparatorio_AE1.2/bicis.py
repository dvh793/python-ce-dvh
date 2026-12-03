import numpy as np
import pandas as pd

viajes_dias = [
    # L   M   X   J
    [84, 96, 78, 102], #ESP
    [60, 72, 66, 81],  #RAM
    [110, 118, 104, 125] #TOS
]
print("Apartado 1")
# Crea un array bidimensional con los datos y muestra su forma y el tipo de sus elementos.
viajes = np.array(viajes_dias)
print(f"1.1 Forma: {viajes.shape} | tipo: {viajes.dtype}")
# Selecciona y muestra los viajes de RAM del miércoles como un único valor.
viajes_jueves = viajes[1,2] 
print(f"1.2 RAM el jueves: {viajes_jueves}")
# Extrae en un solo corte los viajes de RAM y TOS del martes al jueves, ambos incluidos. 
#Muestra el bloque conservando su estructura de filas y columnas.
viajes_semanal = viajes[1:3,1:4]
print("1.3 RAM y TOS, Martes a Jueves: ")
print(viajes_semanal)

print("Apartado 2")
anclajes = [12, 10, 16]
estaciones = ["ESP","RAM","TOS"]
dias =  ["lun","mar","mier","jue"]
# Calcula y muestra dos resúmenes: el total de viajes de cada estación en los cuatro días y la media de viajes de las tres estaciones en cada día. 
#Identifica las estaciones y los días en las salidas.
viajes_total = viajes.sum(axis=1)
media = viajes.mean(axis=0)
print(f"Total: {viajes_total}")
print(f"Media: {media.round(2)}")

for n ,v in zip(estaciones,viajes_total):
    print(n,v)
for n ,v in zip(dias,media.round(2)):
    print(n,v)
#Crea un array con los anclajes. 
#Mediante broadcasting, divide cada fila de viajes por los anclajes de su estación y muestra la matriz de rotación (viajes por anclaje).
anclajes_arr = np.array(anclajes)
viajes_anclaje = viajes / anclajes_arr.reshape(-1, 1)
print("Viajes por anclaje:")
print(viajes_anclaje.round(2))

#Crea y muestra una máscara booleana que marque las rotaciones estrictamente inferiores a 7 viajes por anclaje. 
#Muestra también cuántas celdas cumplen esa condición
print("Máscara (< 7 viajes/anclaje): ")
print(viajes_anclaje < 7)
print(f"Celdas que cumplen: {(viajes_anclaje < 7).sum()}")

print("Apartado 3")
codigos = ["ESP", "RAM", "TOS", "WEY", "ANA", "MER"]
estados = ["activa", "mantenimiento", "activa", "cerrada", "mantenimiento", "activa"]
#Construye una Series de estados indexada por código de estación y muéstrala.
estados = pd.Series(estados, index=codigos)
print(estados)
#Muestra el estado de ANA mediante su etiqueta y el estado de la cuarta estación mediante su posición.
print(f"ANA: {estados.loc["ANA"]} | cuarta estacion: {estados.iloc[3]}")
#Calcula y muestra cuántas estaciones hay en cada estado.
print(estados.value_counts())

print("Apartado 4")

inventario = {
    "estacion": ["ESP", "RAM", "TOS", "WEY", "ANA", "MER"],
    "zona": ["centro", "centro", "periferia", "periferia", "centro", "centro"],
    "anclajes": [12, 10, 16, 14, 18, 11],
    "viajes": [96, 75, 118, 70, 126, 80]
}
# Crea un DataFrame a partir del diccionario y muestra sus dos primeras filas.
df = pd.DataFrame(inventario)
print(df.head(2))
# Añade la columna rotacion con los viajes de cada estación divididos por sus anclajes. Conserva la precisión para ordenar
df["rotacion"] = df.viajes / df.anclajes
print(df)
# Selecciona las estaciones de la zona centro con al menos 75 viajes. Muestra únicamente estacion, viajes y rotacion, ordenadas de mayor a menor rotación.
print(df.loc[(df.viajes >= 75) & (df.zona == "centro") ,["estacion","viajes","rotacion"]].sort_values("rotacion",ascending=False))

print("Apartado 5")
# Carga el CSV con pandas desde el archivo y explóralo antes de tratarlo: tamaño, columnas, primeras y últimas filas, tipos, huecos y resumen del contenido. Después convierte la columna fecha a tipo fecha y muestra las dimensiones de la tabla y el tipo de esa columna.
df = pd.read_csv("viajes.csv")

print(f"Tamaño: {df.shape}")
print(f"Columnas: {list(df.columns)}")
print("Primeras filas:")
print(df.head())
print("Últimas filas:")
print(df.tail())
print("Tipos:")
print(df.dtypes)
print("Huecos por columna:")
print(df.isna().sum())
print("Resumen:")
print(df.describe(include="all"))

# Conversión de la fecha
df["fecha"] = pd.to_datetime(df["fecha"])
print(f"Dimensiones: {df.shape} | tipo de fecha: {df['fecha'].dtype}")

# A partir de las fechas, selecciona la ventana del 1 al 20 de marzo de 2026, ambos incluidos. Conserva solo los registros de ESP o RAM con al menos 100 km. Muestra las filas seleccionadas.
en_ventana = df["fecha"].between("2026-03-01", "2026-03-20")
estacion_ok = df["estacion"].isin(["ESP", "RAM"])
km_ok = df["km"] >= 100

seleccion = df[en_ventana & estacion_ok & km_ok]
print(seleccion)

# Trabaja sobre una copia de la selección. Añade la columna rendimiento dividiendo los km entre los anclajes y muestra las dos lecturas de mayor rendimiento, en orden descendente, con su fecha, estación y rendimiento.
sel = seleccion.copy()
sel["rendimiento"] = sel["km"] / sel["anclajes"]
top2 = sel.nlargest(2, "rendimiento")[["fecha", "estacion", "rendimiento"]]
print(top2)