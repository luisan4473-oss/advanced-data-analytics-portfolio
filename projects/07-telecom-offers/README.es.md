# ¿A quién darle la oferta? Churn, upgrades y un experimento real

**Análisis propio** · [Análisis completo, en inglés](notebook.ipynb) · [English](README.md)

## La respuesta corta

Predecir quién se va es la parte fácil. Que una oferta sea rentable depende de otras tres cosas: **llegar a tiempo, costar poco y probarse contra un grupo de control**.

![Churn según los meses como cliente](figures/first_year_cliff.png)

## Lo que encontré

- **La lista de riesgo llega tarde.** El churn pasa de 15% a los nueve meses a 45% a los once. A los nueve meses, solo el 1% de los clientes con su primer equipo está en la lista del 20% más riesgoso. Para el upgrade funciona mejor una regla de calendario.
- **La base exagera el nivel, no el salto.** Tiene más clientes que se van de lo normal, algo común en datos de enseñanza. Con un churn realista de 2% al mes, el salto sería de cerca de 0,9% a 3,9%.
- **Los regalos casi nunca se pagan.** Incluso en el 10% más riesgoso, una oferta que salva a uno de cada cinco que se iban puede costar unos $6,50 por cliente contactado.
- **El upgrade parece comprar un año, no lealtad.** Quienes tienen un equipo reciente tienen 43% menos *odds* (probabilidad relativa) de irse, y la diferencia se borra en cerca de un año.
- **El experimento real fue muy pequeño.** La oferta de Orange Bélgica bajó el churn de 3,6% a 3,4%, una diferencia que puede ser azar. Para una respuesta confiable hacían falta unos 140.000 clientes, no 11.896.

![Churn según la antigüedad del equipo](figures/handset_age.png)

## Qué haría

1. Contactar a los clientes con su primer equipo a los nueve o diez meses.
2. Ofrecer un upgrade con un nuevo contrato, no un regalo.
3. Dejar siempre un grupo de control al azar, con el tamaño decidido de antemano.

## Límites

- Ninguna base pública que encontré registra qué promoción recibió y aceptó cada cliente. Por eso el proyecto dice cuándo y a quién, **pero no qué promoción**.
- El resultado del upgrade es una relación, no una causa. Quien piensa irse no renueva.
- Los cálculos de dinero suponen 2% de churn mensual y 12 meses de facturación por cliente salvado. El análisis completo muestra otros valores.

**Datos:** Cell2Cell (caso de enseñanza de la Universidad de Duke, 51.047 clientes) y [Orange Bélgica](https://github.com/TheoVerhelst/Churn-Uplift-Dataset-Paper) (Verhelst y otros, CC BY-NC-ND, 11.896 clientes). Sin relación con ninguna de las dos empresas. Para descargarlos: `python scripts/download_churn.py`.
