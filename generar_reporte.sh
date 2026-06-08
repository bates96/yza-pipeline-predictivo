#!/bin/bash

echo "========================================="
echo "  GENERANDO REPORTE DE VENTAS DIARIAS YZA"
echo "========================================="

# Ejecutamos la consulta SQL directamente desde Bash y guardamos el resultado en un archivo txt
sqlite3 yza_corporativo.db <<EOF > reporte_gerencial.txt
.mode table
SELECT producto, 
       SUM(cantidad) AS unidades_vendidas, 
       SUM(cantidad * precio_unitario) AS ingresos_totales
FROM ventas_diarias
GROUP BY producto;
EOF

echo "--> ¡Reporte guardado con éxito en 'reporte_gerencial.txt'!"
echo "Mostrando contenido del reporte:"
echo "-----------------------------------------"
cat reporte_gerencial.txt
