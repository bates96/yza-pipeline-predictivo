Pipeline Predictivo de Inventario - Farmacias YZA

Este proyecto simula un entorno real de Ingeniería de Datos y Ciencia de Datos aplicado al sector retail farmacéutico.

## Componentes del Proyecto

1. **ETL y Limpieza (Python & Pandas):** Toma un archivo de ventas sucias de la sucursal, elimina duplicados, estandariza nombres de productos y maneja valores nulos.
2. **Almacenamiento (SQL & SQLite):** Carga los datos limpios de manera estructurada en una base de datos relacional.
3. **Automatización (Bash Linux):** Un script en shell (`.sh`) que genera reportes gerenciales agregados de forma automática.
4. **Predicción de Demanda (Machine Learning):** Una Regresión Lineal con `scikit-learn` que analiza el histórico de ventas y predice la demanda de stock para los días siguientes.

## Tecnologías Utilizadas
* Linux Terminal / Bash
* Python 3 (Pandas, Scikit-Learn, SQLAlchemy, NumPy)
* SQLite3 (SQL)
* Git & GitHub
