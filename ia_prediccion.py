import pandas as pd
from sqlalchemy import create_engine
from sklearn.linear_model import LinearRegression
import numpy as np

# 1. Conectar a la BD y extraer los datos históricos que guardamos antes
engine = create_engine("sqlite:///yza_corporativo.db")
df = pd.read_sql("SELECT * FROM ventas_diarias WHERE producto='PARACETAMOL'", con=engine)

print("--> Datos extraídos de la BD para el modelo de IA.")

# 2. Preparar las variables para el modelo matemático
# X (Variable independiente): El número de día (1, 2, 3... 10)
# Convertimos el índice de filas en nuestra variable de tiempo de forma simple
df['dia_numero'] = np.arange(len(df)) + 1
X = df[['dia_numero']] 

# y (Variable dependiente): La cantidad vendida que queremos predecir
y = df['cantidad']

# 3. Entrenar el modelo de Regresión Lineal
print("--> Entrenando el modelo de Inteligencia Artificial (Regresión Lineal)...")
modelo = LinearRegression()
modelo.fit(X, y)

# 4. Hacer predicciones para el futuro (Días 11 y 12)
dias_futuros = np.array([[11], [12]])
predicciones = modelo.predict(dias_futuros)

print("\n=========================================")
print("   RESULTADOS DE PREDICCIÓN DE DEMANDA   ")
print("=========================================")
print(f"Predicción para el Día 11: {round(predicciones[0], 2)} unidades.")
print(f"Predicción para el Día 12: {round(predicciones[1], 2)} unidades.")
print("=========================================\n")
