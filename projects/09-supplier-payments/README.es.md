# ¿Cuánto dinero hará falta para pagar a los proveedores el próximo mes?

**Análisis propio** · [Análisis completo, en inglés](notebook.ipynb) · [English](README.md)

## La respuesta corta

Usar el mes pasado como presupuesto del siguiente falla por 24% en promedio. Combinar la temporada, la historia y **las facturas aún abiertas** baja el error a 14%, y reduce a la mitad el dinero sin usar con un faltante parecido.

![Error promedio de cada método](figures/methods.png)

## Antecedente

El proyecto se inspira en un trabajo que hice en una empresa farmacéutica: proyectar los pagos a proveedores del mes siguiente. Los datos de una empresa son privados, así que uso $2.470 millones en pagos reales de un departamento público de salud de Estados Unidos.

## Lo que encontré

- **Hay un ritmo.** Junio, el cierre del año fiscal, está 35% por encima del mes promedio.
- **Lo simple llega lejos.** El promedio de 12 meses ajustado por temporada falla por 17% y cabe en una hoja de cálculo.
- **Las facturas abiertas son la mejor pista**, y el equipo de finanzas ya las tiene.
- **Un mejor pronóstico libera dinero.** Con una reserva pensada para cubrir ocho de cada diez meses, el dinero sin usar baja de $7,0 a $3,5 millones por mes.

![Presupuesto con reserva frente a los pagos reales](figures/budget.png)

## Límites

La reserva cubrió el 74% de los meses y no el 80% esperado, así que en la práctica elegiría un nivel más alto. El método sirve para otras empresas, las cifras no. Los pagos grandes y únicos aún necesitan una revisión manual.

**Datos:** [Condado de Montgomery, Maryland, County Spending](https://data.montgomerycountymd.gov/d/vpf9-6irq), de 2013 a 2026. Para descargarlos: `python scripts/download_payments.py`.
