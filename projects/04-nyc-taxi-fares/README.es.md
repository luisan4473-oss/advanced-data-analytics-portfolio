# Tarifas de taxi en Nueva York

[Análisis completo, en inglés](notebook.ipynb) · [English](README.md) · Regresión, variables sin fugas, intervalos de predicción

## La respuesta corta

En rutas conocidas, la tarifa se puede cotizar antes del viaje con un error promedio de **$2,22** y un rango que acierta el 92% de las veces. En rutas nuevas no se debería cotizar.

![Rango cotizado y tarifa real](figures/fare_ranges.png)

## Qué hace distinto a este análisis

- **Encuentra y corrige una fuga.** Si los promedios por ruta se calculan antes de separar los datos, cada viaje de prueba influye en su propia predicción. Sin la fuga, el R² baja de 0,86 a 0,66. Un [método con pruebas automáticas](../../src/adaport/features.py) lo lleva a 0,74 de forma honesta.
- **Se prueba con el futuro.** Se entrena de enero a agosto y se evalúa en noviembre y diciembre.
- **Da un rango.** El rango de 90% contuvo la tarifa real en el 89,6% de los viajes.
- **Muestra dónde falla.** En rutas nunca vistas (9% de los viajes) el error es cuatro veces mayor.

![Efecto de la fuga](figures/leakage.png)

## Recomendaciones

1. Mostrar un rango de precio en rutas conocidas.
2. En rutas nuevas, usar el taxímetro o la distancia de un servicio de mapas.

## Límites

Son cerca de 22.000 viajes de 2017, por zona y no por dirección exacta. No incluyen clima, tráfico ni eventos.
