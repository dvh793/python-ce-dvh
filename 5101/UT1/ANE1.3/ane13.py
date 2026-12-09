import numpy as np
import pandas as pd

print("### 1.1 ###")
#Hay cambiar el codigo_postal a str porque luego hay que trabajar con el.
clientes = pd.read_csv("entrada/clientes.csv",encoding="latin-1",sep=";", decimal=",", dtype={"codigo_postal": str}) 
print("Forma:", clientes.shape)
print(f"codigo_postal: {clientes["codigo_postal"].dtype}")
print(f"potencia_contrada_kw: {clientes["potencia_contratada_kw"].dtype}")
print(f"telefono: {clientes["telefono"].dtype}")

print("### 1.2 ###")
total = clientes["potencia_contratada_kw"].sum()
media = clientes["potencia_contratada_kw"].mean()
print(f"Total: {total.round(2)}")
print(f"Media: {media.round(2)}")

print("### 1.3 ###")
las_palmas = clientes["codigo_postal"].str.startswith("35")
lp = clientes[las_palmas]
print(f"Clientes: {len(lp)}")
print(clientes.loc[las_palmas, ["nombre", "municipio", "codigo_postal"]].head(3))

print("### 2.1 ###")
accesos = pd.read_csv("entrada/accesos.txt", sep="\t", skiprows=2)
print("2.1 Columnas:", list(accesos.columns))
print("    Tipo de fecha_hora:", accesos["fecha_hora"].dtype)
