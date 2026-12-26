# Día 10 del mes: ¿cómo van a cerrar las campañas?

**Proyecto propio con datos simulados** · [**Abrir el tablero interactivo**](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/?lang=es) · [Análisis completo, en inglés](notebook.ipynb) · [English](README.md)

## La respuesta corta

Dividir la ganancia hasta hoy para los días y multiplicar por treinta es la forma habitual de proyectar un mes. El día 10 falla por 3,9%, y el día 25 por más todavía. Una proyección que mira **cada campaña, sus contactos planificados y las ventas que vienen en camino** falla por 1,6% y 0,5%.

![Error promedio según el día del mes](figures/errors.png)

## Antecedente

Se inspira en un trabajo que hice en telecomunicaciones: proyectar las ganancias de cada segmento según el rendimiento actual de las campañas para atraer, mantener, hacer upgrade y retener clientes. No encontré una base pública con ese detalle, así que construí una **empresa inventada** con reglas conocidas. Las cifras no describen a ninguna empresa real.

## Lo que encontré

- **Encuentra antes los problemas.** El día 10 detecta el 83% de las campañas con problemas, contra 73% del atajo.
- **El día 15 ambos encuentran la misma cantidad.** La ventaja es el tiempo para reaccionar.
- **Algunas ventas desaparecen al cierre.** De las ventas de captación que vienen de contactos de los últimos cinco días, el 59% se registra en el mes siguiente.

## Límites

El método conoce el tipo de reglas de la simulación, así que con datos reales la ventaja probablemente sería menor. El proyecto muestra cómo y por qué funciona, no cuánto ganaría una empresa.
