import json
from pathlib import Path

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

print("### 2.2 ###")
accesos["fecha_hora"] = pd.to_datetime(accesos["fecha_hora"], format="%d/%m/%Y %H:%M")
print(accesos["fecha_hora"].min())
print(accesos["fecha_hora"].max())

print("### 2.3 ###")
filtro = accesos[accesos["fecha_hora"] < "2026-04-04"]
entradas_centro = filtro.groupby("centro")["entradas"].sum()
print("2.3 Registros anteriores al 4 de abril:", len(filtro))
print(entradas_centro)

print("### 3.1 ###")
print("Hojas:", pd.ExcelFile("entrada/reservas.xlsx").sheet_names)
print("### 3.2 ###")
res = pd.read_excel("entrada/reservas.xlsx", sheet_name="Reservas", header=3,
                    usecols=["reserva_id", "pista", "fecha", "estado"])
print(" Forma:", res.shape)
print(res.head(3))
print("### 3.3 ###")
print(res["estado"].value_counts())


print("### 4.1 ###")
with open("entrada/averias.json", encoding="utf-8") as f:
    registros = json.load(f)
print("Registros:", len(registros), "| claves:", list(registros[0]))

print("### 4.2 ###")
av = pd.json_normalize(registros)
print("Columnas:", list(av.columns))

print("### 4.3 ###")
print(av.groupby("responsable.servicio")["coste"].sum())

print("### 5.1 ###")
Path("salida").mkdir(exist_ok=True)
cols = ["nombre", "municipio", "codigo_postal", "potencia_contratada_kw"]
lp[cols].to_csv("salida/lp_es.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")
with open("salida/lp_es.csv", encoding="utf-8-sig") as f:
    print("5.1 Primeras líneas de lp_es.csv:")
    for _ in range(3):
        print("   ", f.readline().rstrip())

print("### 5.2 ###")
with pd.ExcelWriter("salida/resumen.xlsx") as xw:
    lp[cols].to_excel(xw, sheet_name="LasPalmas", index=False)
    entradas_centro.to_excel(xw, sheet_name="Entradas")
print("Hojas de resumen.xlsx:", pd.ExcelFile("salida/resumen.xlsx").sheet_names)

print("### 5.3 ###")
av["abierta"] = pd.to_datetime(av["abierta"])
av.to_json("salida/averias.json", orient="records", date_format="iso", force_ascii=False)
print("   ", json.loads(Path("salida/averias.json").read_text(encoding="utf-8"))[0])

print("### 5.4 ###")

lp[cols].to_csv("salida/lp.csv", index=False)
lp[cols].to_parquet("salida/lp.parquet", index=False)
desde_csv = pd.read_csv("salida/lp.csv")
desde_pq = pd.read_parquet("salida/lp.parquet")
print("    CSV:", desde_csv.loc[0, "codigo_postal"], desde_csv["codigo_postal"].dtype)
print("    Parquet:", desde_pq.loc[0, "codigo_postal"], desde_pq["codigo_postal"].dtype)