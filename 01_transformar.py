import csv
import pandas as pd
import requests
import numpy as np
import psycopg2
from dotenv import load_dotenv
import os
from psycopg2.extras import execute_values

ruta = "sales_data_sample.csv"
ruta_paises = "paises.csv"
ruta_clientes = "clientes.csv"

load_dotenv(r"/home/coders/Escritorio/desempeño/.env")
conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)
cur = conn.cursor()
##CARGAR PAISES
# paises = pd.read_csv("./csv/resultado.csv")

# query_paises = """
# INSERT INTO paises (nombre, capital, region, poblacion)
# VALUES %s
# ON CONFLICT (nombre) DO NOTHING;
# """

# execute_values(cur, query_paises, paises.values.tolist())
# conn.commit()

## CARGAR CLIENTES A POSTGRES

# clientes = pd.read_csv("./csv/filter_clientes.csv")
# query_clientes = """
# INSERT INTO clientes (id_cliente, nombre, ciudad, pais)
# VALUES %s
# ON CONFLICT (id_cliente) DO NOTHING;
# """
# execute_values(cur, query_clientes, clientes.values.tolist())
# conn.commit()


##CARGAR PRODUCTOS A POSTGRES

# productos = pd.read_csv("./csv/filter_productos.csv")

# query_productos = """
# INSERT INTO productos (id_producto, producto_codigo, categoria)
# VALUES %s
# ON CONFLICT (producto_codigo) DO NOTHING;
# """

# execute_values(cur, query_productos, productos.values.tolist())
# conn.commit()

ventas = pd.read_csv("./csv/sales_actualizado.csv")

query_ventas = """
INSERT INTO ventas (
    orderNumber,orderDate, quantityOrdered, priceEach, sales,
    country, id_cliente, id_producto
)
VALUES %s;
"""

execute_values(cur, query_ventas, ventas.values.tolist())
conn.commit()


#TRAER DATOS DEL API Y CONVERTIR EN CSV PAISES
#url = "https://restcountries.com/v3.1/all?fields=name,capital,region,population"
# response = requests.get(url)
# data = response.json()
# df = pd.json_normalize(data)
# df.to_csv("paises.csv", index=False)

#TRAER DATOS DEL API Y CONVERTIR EN CSV CLIENTES
# url = "https://randomuser.me/api/?results=100"
# data = requests.get(url).json()
# usuarios = data["results"] 
# df = pd.json_normalize(usuarios)
# print(df.head())
# df.to_csv("clientes.csv", index=False)


#ASIGNAR IDS DE MANERA ALEATORIA A LA TABLA DE VENTAS FILTRADA
# with open(ruta_clientes,newline="",encoding="latin-1",errors="replace") as f:
#     reader = csv.DictReader(f)
#     df = pd.read_csv(ruta_clientes,encoding="latin-1")
#     ids = df["login.uuid"].tolist()

# df_ordenes = pd.read_csv("filter_sales_data.csv")
# df_ordenes["id_cliente"] = np.random.choice(ids, size=len(df_ordenes))
# df_ordenes.to_csv("ordenes_con_clientes.csv", index=False)

##CREACION CSV DE CLIENTES
# nuevo_csv_clientes = []
# with open(ruta_clientes,newline="",encoding="latin-1",errors="replace") as f:
#     reader = csv.DictReader(f)
#     df = pd.read_csv(ruta_clientes,encoding="latin-1")
#      # pd.set_option('display.max_columns',None)
    
#     for fila in reader:
#         registro = {
#         "id_cliente": fila['login.uuid'],
#         "nombre": fila['name.first'],
#         "ciudad":fila['location.city'],
#         "pais":fila['location.country'],
#         }
        
#         nuevo_csv_clientes.append(registro)
        
#     with open('filter_clientes.csv','w',newline='',encoding='utf-8') as file:
#         writer = csv.DictWriter(file,fieldnames=["id_cliente", "nombre", "ciudad", "pais"])
#         writer.writeheader()
#         writer.writerows(nuevo_csv_clientes)

##CREACION CSV DE PRODUCTOS
# nuevo_csv_productos = []
# with open(ruta,newline="",encoding="latin-1",errors="replace") as f:
#     reader = csv.DictReader(f)
#     df = pd.read_csv(ruta_clientes,encoding="latin-1")
#       # pd.set_option('display.max_columns',None)
#     i = 0
#     code= set()
#     for fila in reader:
#         if fila['PRODUCTCODE'] in code:
#             continue
#         else:
#             code.add(fila['PRODUCTCODE'])
#         registro = {
#         "id_producto": i,
#         "producto_codigo": fila['PRODUCTCODE'],
#         "categoria":fila['PRODUCTLINE']
#         }
#         i = i + 1
#         nuevo_csv_productos.append(registro)
        
#     with open('filter_productos.csv','w',newline='',encoding='utf-8') as file:
#         writer = csv.DictWriter(file,fieldnames=["id_producto", "producto_codigo", "categoria"])
#         writer.writeheader()
#         writer.writerows(nuevo_csv_productos)







# nueva_csv = []
# with open(ruta,newline="",encoding="latin-1",errors="replace") as f:
#     reader = csv.DictReader(f)
    # df = pd.read_csv(ruta,encoding="latin-1")
    # pd.set_option('display.max_columns',None)
    
    # for fila in reader:
    #     registro = {
    #     "orderNumber": fila['ORDERNUMBER'],
    #     "orderDate": fila['ORDERDATE'],
    #     "productCode":fila['PRODUCTCODE'],
    #     "quantityOrdered":fila['QUANTITYORDERED'],
    #     "priceEach":fila['PRICEEACH'],
    #     "sales":fila['SALES'],
    #     "country":fila['COUNTRY']
    #     }
        
    #     nueva_csv.append(registro)
        
    # with open('filter_sales_data.csv','w',newline='',encoding='utf-8') as file:
    #     writer = csv.DictWriter(file,fieldnames=["orderNumber", "orderDate", "productCode", "quantityOrdered","priceEach","sales","country"])
    #     writer.writeheader()
    #     writer.writerows(nueva_csv)
    
    
    
    
# with open(ruta_paises,newline="",encoding="latin-1",errors="replace") as f:
#     reader = csv.DictReader(f)
#     df = pd.read_csv(ruta_paises,encoding="latin-1")
#     pd.set_option('display.max_columns',None)
#     df = df.drop(columns=["name.nativeName.hun.common", "name.nativeName.tir.official",])
#     df = df.loc[:, df.isna().mean() < 0.95]
       
#     print(df.head())





##MERGE TABLA DE VENTAS Y PRODUCTOS PARA CAMBIAR PRODUCTOCODE POR ID_PRODUCT
# ventas = pd.read_csv("ordenes_con_clientes.csv")
# productos = pd.read_csv("filter_productos.csv")
# ventas["productCode"] = ventas["productCode"].astype(str).str.strip()
# productos["producto_codigo"] = productos["producto_codigo"].astype(str).str.strip()

# ventas = ventas.merge(
#     productos[["producto_codigo", "id_producto"]],
#     left_on="productCode",
#     right_on="producto_codigo",
#     how="left"
# )

# ventas = ventas.drop(columns=["producto_codigo"])
# ventas.to_csv("ventas_con_id.csv", index=False)


# paises = pd.read_csv("sales_data_sample_clientes_productos.csv")
# paises_grande = pd.read_csv("paises.csv")
# print(paises_grande['name.common'].unique())



# paises["country"] = paises["country"].replace("UK","Ukraine")
# paises["country"] = paises["country"].replace("USA","United States")
# paises["country"] = paises["country"].replace("uk","Ukraine")

# print(paises["country"].unique())
# paises.to_csv("sales_actualizado.csv", index=False, encoding="utf-8")

# nuevos_paises = pd.read_csv("sales_actualizado.csv")
# nuevo_paises_csv = nuevos_paises['country']
# nuevo_paises_csv.to_csv("sales_actualizado2.csv",index=False,encoding="utf-8")

# paises = pd.read_csv("paises.csv")
# paises = paises[["capital","region","population","name.common"]]
# paises_capital = pd.read_csv("sales_actualizado2.csv")
# paises["name.common"] = paises["name.common"].str.lower().str.strip()
# paises_capital["country"] = paises_capital["country"].str.lower().str.strip()

# df = paises_capital.merge(
#     paises,
#     left_on = "country",
#     right_on = "name.common",
#     how = "left"
# )

# df.to_csv("resultado.csv", index=False)