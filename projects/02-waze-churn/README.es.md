# Abandono de usuarios en Waze

[Análisis completo, en inglés](notebook.ipynb) · [English](README.md) · Pruebas de hipótesis, comparación de modelos, diseño de experimentos

## La respuesta corta

Los datos permiten **ordenar a quién contactar, pero no dar una alerta temprana**. Contactar al 20% más riesgoso alcanza al 44% de quienes abandonan, 2,2 veces más que elegir al azar.

![Usuarios que abandonan alcanzados según cuántos se contactan](figures/cumulative_gain.png)

## Qué hace distinto a este análisis

- **Un modelo más complejo no ayuda.** Una regresión logística con dos variables rinde igual que gradient boosting con todas (ROC AUC de 0,75).
- **La mejor variable tiene un problema de tiempo.** Los días activos se cuentan en el mismo mes del abandono, así que usar poco la app es en parte consecuencia de irse. Sin esos conteos, el resultado baja a 0,61.
- **Los datos tienen algo físicamente imposible.** La mitad de los usuarios promedia más de 120 km/h durante todo un mes.
- **Termina en una decisión.** Una prueba A/B en el 20% más riesgoso necesita 2.432 usuarios por grupo para detectar una reducción relativa de 10%. Con todos los usuarios necesita 6.988.

## Recomendaciones

1. Tomar la actividad de un mes y el abandono del siguiente, y rehacer el modelo.
2. Revisar cómo se registran la distancia y el tiempo de manejo.
3. Mientras tanto, hacer el experimento de retención en el 20% más riesgoso.

## Límites

Los datos se crearon para el curso y cubren un mes. No dicen por qué se van los usuarios.
