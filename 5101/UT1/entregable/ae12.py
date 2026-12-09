import numpy as np
import pandas as pd

produccion_dias = [
    # L    M    X    J
    [118, 132, 105, 142],  # ALM
    [90, 115, 98, 121],  # GUA
    [144, 150, 138, 156],  # TEJ
]

print("### Apartado 1 ###")
# 1.Crea un array bidimensional con los datos y muestra su forma y el tipo de sus elementos.
produccion = np.array(produccion_dias)
print(f"1.1 Forma: {produccion.shape} | tipo: {produccion.dtype}")
# 2.Selecciona y muestra la producción de GUA del miércoles como un único valor.
prod_gua_miercoles = produccion[1, 2]
print(f"1.2 GUA el miércoles: {prod_gua_miercoles}")
# 3.Extrae en un solo corte la producción de GUA y TEJ del martes al jueves, ambos incluidos.
# Muestra el bloque conservando su estructura de filas y columnas.
prod_semanal = produccion[1:3, 1:4]
print("1.3 GUA y TEJ, martes a jueves:")
print(prod_semanal)


print("### Apartado 2 ###")

potencias = [20, 15, 25]
# 1.Calcula y muestra dos resúmenes: la producción total de cada planta en los cuatro días y la producción media de las tres plantas en cada día. Identifica las plantas y los días en las salidas.
prod_total = produccion.sum(axis=0)
# Aqui podemos observar que de los 4 dias, el dia que mas producción se genera entre todas las plantas son los jueves (419)
print(f"2.1 Produccion total por dia: {prod_total}")
prod_media = produccion.mean(axis=1)
# Aqui podemos observar que la planta que mejor rendimiento tiene de media es TEJ (147)
print(f"2.2 Produccion media por planta: {prod_media}")

# 2.Crea un array con las potencias. Mediante broadcasting, divide cada fila de producción por la potencia de su planta y muestra la matriz de rendimiento en kWh/kW.
potencias_arr = np.array(potencias)
rendimiento = produccion / potencias_arr.reshape(-1, 1)
print("2.2 Rendimiento de las plantas:")
print(rendimiento.round(2))
# Podemos observar que la planta con mejor rendimiento es GUA, que supera en rendimiento a las otras 2 durante toda la semana aunque tiene menos potencia instalada (15 frente a 20 y 25)

# 3.Crea y muestra una máscara booleana que marque los rendimientos estrictamente inferiores a 5,5 kWh/kW. Muestra también cuántas celdas cumplen esa condición.
mascara = rendimiento < 5.5
print("2.3 Rendimientos inferiores a 5.5:")
print(mascara)
print(f"Celdas que cumplen: {mascara.sum()}")

print("### Apartado 3 ###")

codigos = ["ALM", "GUA", "TEJ", "TAM", "MOG", "ART"]
estados = ["operativa", "revision", "operativa", "parada", "revision", "operativa"]

# 1.Construye una Series de estados indexada por código de planta y muéstrala.
estados_estacion = pd.Series(estados, index=codigos)
print("3.1 Estado de las estaciones:")
print(estados_estacion)
# 2.Muestra el estado de MOG mediante su etiqueta y el estado de la cuarta planta mediante su posición.
print(
    f"3.2 MOG: {estados_estacion.loc['MOG']} | cuarta estación: {estados_estacion.iloc[3]}"
)

# 3.Calcula y muestra cuántas plantas hay en cada estado
print("3.3 Plantas por estado")
print(estados_estacion.value_counts())


print("### Apartado 4 ###")

inventario = {
    "planta": ["ALM", "GUA", "TEJ", "TAM", "MOG", "ART"],
    "zona": ["norte", "norte", "sur", "sur", "norte", "norte"],
    "potencia_kw": [20, 15, 25, 18, 22, 19],
    "energia_kwh": [132, 115, 150, 94, 120, 106],
}

# 1.Crea un DataFrame a partir del diccionario y muestra sus dos primeras filas.
df = pd.DataFrame(inventario)
print(f" 4.1 2 primeras filas del dataframe: {df.head(2)}")
# 2.Añade la columna rendimiento con la energía de cada planta dividida por su potencia. Conserva la precisión para ordenar.
df["rendimiento"] = df.energia_kwh / df.potencia_kw
print("4.2 DataFrame con nueva columna:")
print(df)
# 3.Selecciona las plantas de la zona norte cuya energía sea de al menos 110 kWh. Muestra únicamente planta, energia_kwh y rendimiento, ordenadas de mayor a menor rendimiento.
plantas_norte = df.loc[
    (df.zona == "norte") & (df.energia_kwh >= 110),
    ["planta", "energia_kwh", "rendimiento"],
].sort_values("rendimiento", ascending=False)
print("3.3 Plantas de la zona norte cuya energia es de al menos 110 kWh")
print(plantas_norte)

print("### Apartado 5 ###")

# 1.Carga el CSV con pandas desde el archivo y muestra las dimensiones de la tabla y el tipo de la columna fecha una vez convertida a tipo fecha.
df = pd.read_csv("lecturas.csv")
df["fecha"] = pd.to_datetime(df["fecha"])
print(f" 5.1 Dimensiones: {df.shape} | tipo de fecha: {df['fecha'].dtype}")

# 2.A partir de las fechas, selecciona la ventana del 1 al 20 de febrero de 2026, ambos incluidos. Conserva solo los registros de ALM o GUA con energía de al menos 100 kWh. Muestra las filas seleccionadas.
en_ventana = df["fecha"].between("2026-02-01", "2026-02-20")
plantas_ok = df["planta"].isin(["ALM", "GUA"])
energia_ok = df["energia_kwh"] >= 100
seleccion = df[en_ventana & plantas_ok & energia_ok]
print("5.2 ALM y GUA + 100kWh del 01/02 al 20/02:")
print(seleccion)

# 3.Trabaja sobre una copia de la selección. Añade la columna rendimiento dividiendo la energía entre la potencia y muestra las dos lecturas de mayor rendimiento, en orden descendente, con su fecha, planta y rendimiento.
copia = seleccion.copy()
copia["rendimiento"] = copia["energia_kwh"] / copia["potencia_kw"]
top2 = copia.nlargest(2, "rendimiento")[["fecha", "planta", "rendimiento"]]
print("5.3 Rendimientos mas altos:")
print(top2)

# Podemos observar que aunque la planta que mas energia generó fue ALM el 05/02, no coincide con la de mayor rendimiento que fue GUA el 10/02.
# Esto se debe a que GUA aprovechó mejor la potencia instalada, ya que generó mas electricidad necesitando menos potencia. Podemos observarlo comparando los rendimientos.
