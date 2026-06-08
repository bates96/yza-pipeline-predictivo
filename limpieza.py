import pandas as pd
from sqlalchemy import create_engine

print("--> Leyendo el archivo de ventas sucias...")
df = pd.read_csv("ventas_sucias.csv")

# [Tu lógica anterior de limpieza]
df = df.drop_duplicates()
df['producto'] = df['producto'].str.upper()
df = df.dropna(subset=['producto', 'precio_unitario'])
df['cliente_id'] = df['cliente_id'].fillna("ANÓNIMO")

print("--> Datos limpios en memoria.")

# =======================================================
# NUEVO: PASO 5. Cargar los datos en una Base de Datos SQL
# =======================================================
print("--> Conectando a la base de datos SQLite...")
# Creamos un archivo de base de datos llamado 'yza_corporativo.db'
engine = create_engine("sqlite:///yza_corporativo.db")

# Guardamos el DataFrame en una tabla llamada 'ventas_diarias'
# If_exists='replace' significa que si la tabla ya existe, la sobrescribe
df.to_sql("ventas_diarias", con=engine, if_exists="replace", index=False)

print("--> ¡Éxito! Datos cargados en la tabla 'ventas_diarias'.")
