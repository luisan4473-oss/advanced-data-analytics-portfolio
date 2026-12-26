# De un dólar a cincuenta centavos: ingreso y sexo en Ecuador

**Análisis propio** · [Análisis completo, en inglés](notebook.ipynb) · [English](README.md)

## La respuesta corta

Por cada dólar de ingreso laboral del hombre promedio en Ecuador, la mujer promedio tiene **50 centavos**. La mayor parte de la diferencia no está en cuánto se paga la hora. Está en **quién tiene un trabajo pagado**.

![A dónde se van los centavos entre el hombre y la mujer promedio](figures/from_one_dollar.png)

| Paso | Centavos que se pierden |
|---|---|
| Menos mujeres tienen empleo (50% contra 75%) | 34 |
| Más mujeres trabajan sin recibir ingresos | 8 |
| Menos horas de trabajo pagado (34 contra 39 por semana) | 7 |
| Ingreso por hora | 1 |

## Lo que la comparación habitual no muestra

- **El tamaño de la brecha depende de a quién se cuenta.** Es de 14% entre quienes tienen ingresos, 24% entre todas las personas con empleo y 50% entre todas las personas adultas.
- **La igualdad por hora es una ilusión.** Por hora trabajada, las mujeres reciben 99 centavos por dólar. Pero tienen más educación: con la misma educación y edad, ganan **19% menos**.
- **Es un piso, no un techo.** Entre los ingresos más bajos la mujer gana cerca de la mitad, y cerca de los más altos la diferencia casi desaparece.
- **Es mayor donde hay niños pequeños.** Con un menor de 6 años en casa, las mujeres tienen 34 centavos por cada dólar de los hombres, contra 56 centavos cuando no hay menores de edad.

![Educación e ingreso por hora según sexo](figures/education_paradox.png)

![Brecha por provincia](figures/provinces.png)

## Por qué se puede confiar en estas cifras

- Usan los microdatos oficiales: 334.786 personas en 104.738 hogares.
- Antes de cualquier resultado nuevo, el análisis reproduce las tasas de empleo por sexo que publica el INEC y su error de muestreo.
- Los intervalos respetan el diseño de la encuesta.
- La brecha por hora se comprobó con un segundo método basado en machine learning (18%).

## Límites

La encuesta muestra relaciones en un momento, no causas. Los ingresos son declarados por las personas. El 19% sin explicar no es una medida directa de discriminación, porque no se observan la experiencia ni otros factores.

**Fuente:** INEC, ENEMDU anual 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Los cálculos son propios y no representan al INEC. Para descargar los datos: `python scripts/download_enemdu.py`.
