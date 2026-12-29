# ¿Cuándo compran auto los ecuatorianos? A prueba cinco temporadas

**Análisis propio** · [Análisis completo, en inglés](notebook.ipynb) · [English](README.md)

## La respuesta corta

De cinco temporadas populares, solo una aparece en los datos nacionales: **el fin de año, gracias a noviembre**. Hay un patrón más fuerte que ocurre todos los meses: **el 28% de los autos se compra en los últimos tres días**.

![Cinco temporadas frente a los meses cercanos](figures/five_seasons.png)

## Antecedente

En 2024, durante mi práctica universitaria en Diners Club, trabajé en un plan para mejorar el uso del financiamiento vehicular. Ese proyecto planteó cinco temporadas de compra, estimó que los socios renuevan su vehículo cada tres años aproximadamente y diseñó un plan de correos y llamadas por segmento.

Sus datos son internos y no se usan aquí. Esta es una prueba nueva e independiente de las mismas ideas, con datos públicos de casi un millón de autos.

## Lo que encontré

- **Noviembre está 15% por encima de los meses cercanos**, todos los años. Marzo, diciembre en la Costa y mayo en la Sierra no destacan. Febrero es bajo para los autos de más de $40.000.
- **Se cumple en las personas, no solo en las empresas.** Las empresas compran cerca de uno de cada cinco de estos autos. Sin ellas, noviembre sigue 13% más alto, pero noviembre y diciembre juntos no destacan con claridad.
- **El marzo más fuerte fue por un impuesto.** En marzo de 2024 las compras subieron 67% antes del alza del IVA. Incluir ese año crearía una falsa temporada de +11%.
- **El calendario ayuda poco a pronosticar.** Baja el error de 7,9% a 6,9%.

![Autos comprados según el día del mes](figures/end_of_month.png)

## Qué haría

1. Contactar a los clientes a inicios de mes, para que el crédito esté listo antes de los últimos días.
2. Hacer la campaña más grande en noviembre.
3. Probar las otras fechas con un grupo de control antes de volver a pagar por ellas.

## Límites

Son todos los autos de uso particular del país, y los clientes de un banco pueden comportarse distinto. Los datos no muestran si hubo crédito, si hay hijos ni cada cuánto una persona renueva su vehículo.

**Datos:** [SRI, vehículos nuevos](https://www.sri.gob.ec/datasets), de 2018 a octubre de 2026. Los cálculos son propios y no representan al SRI ni a Diners Club. Para descargarlos: `python scripts/download_vehicles.py`.
