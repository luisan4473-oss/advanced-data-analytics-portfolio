# Análisis de datos que termina en una decisión

**[Luis Figueroa](https://github.com/luisan4473-oss)** · Análisis de datos en Ecuador · [Certificado Google Advanced Data Analytics](https://www.coursera.org/account/accomplishments/specialization/L8Z91NNDC7IV) · [LinkedIn](https://www.linkedin.com/in/luis-figueroa-240b14271/) · [English version](README.md)

[![tests](https://github.com/luisan4473-oss/advanced-data-analytics-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/luisan4473-oss/advanced-data-analytics-portfolio/actions/workflows/tests.yml)

He trabajado con datos en telefonía, farmacéutica y servicios financieros. Este portafolio tiene diez proyectos, un juego y un tablero interactivo de campañas. Cada proyecto hace la pregunta que viene después de un buen resultado: **¿podemos confiar en él y qué hacemos con él?**

[**Visitar la página del portafolio**](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/?lang=es) · [Tablero de campañas](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/?lang=es) · [Juego](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/play/?lang=es)

| [![Tablero de campañas](docs/board.jpg)](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/?lang=es) | [![El juego](docs/game.jpg)](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/play/?lang=es) |
|---|---|
| **[¿Cómo va a cerrar el mes?](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/?lang=es)** Mueve el día y mira hacia dónde va cada campaña. Datos simulados. | **[¿Lo lanzarías?](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/play/?lang=es)** Juzga cinco propuestas de lanzamiento con modelos reales y recibe tu puntaje. |

## Empieza por estos tres

### [La lista de retención llega tarde](projects/07-telecom-offers/README.es.md)

En una base de 51.047 clientes de telefonía, el churn salta de 15% a 45% entre los meses nueve y once. La base tiene más clientes que se van que la vida real, pero lo importante es el salto. En el mes nueve, un modelo de riesgo casi no señala a nadie. La oferta debe seguir el calendario y probarse con un grupo de control.

![Churn según los meses como cliente](projects/07-telecom-offers/figures/first_year_cliff.png)

### [De un dólar a cincuenta centavos](projects/06-ecuador-income-gap/README.es.md)

Por cada dólar de ingreso laboral del hombre promedio en Ecuador, la mujer promedio tiene 50 centavos. Con la encuesta oficial, sigo a dónde va cada centavo. La mayoría se pierde antes de que alguien fije un sueldo, en el acceso al trabajo pagado.

![A dónde van los centavos](projects/06-ecuador-income-gap/figures/from_one_dollar.png)

### [El modelo perfecto que no se debe usar](projects/03-tiktok-claims/README.es.md)

Un clasificador de texto llega a 100% de exactitud. Separé las partes de cada frase y encontré que aprendió cómo empiezan, no lo que dicen.

![Rendimiento con cada parte de la frase](projects/03-tiktok-claims/figures/framing_vs_statement.png)

## Todos los proyectos

**De problemas en los que he trabajado**

| Proyecto | Pregunta | Hallazgo principal |
|---|---|---|
| [**7. Ofertas de retención en telefonía**](projects/07-telecom-offers/README.es.md) (análisis propio) | ¿A quién darle una oferta y cuándo? | La lista de riesgo llega tarde: el churn salta de 15% a 45% en dos meses, y un experimento real muestra lo difícil que es probar que una oferta funciona |
| [**8. Temporadas de compra de autos en Ecuador**](projects/08-vehicle-seasons/README.es.md) (análisis propio) | ¿Cuándo ofrecer financiamiento vehicular? | De cinco temporadas populares, solo se sostiene el fin de año. Los últimos tres días de cada mes traen el 28% de las compras |
| [**9. Pagos a proveedores**](projects/09-supplier-payments/README.es.md) (análisis propio) | ¿Cuánto dinero hará falta el próximo mes? | La temporada, la historia y las facturas abiertas bajan el error de 24% a 14% |
| [**10. Proyección de campañas**](projects/10-campaign-projection/README.es.md) (datos simulados) | El día 10, ¿cómo va a cerrar el mes? | Proyectar cada campaña encuentra el 83% de los problemas el día 10. [Prueba el tablero](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/?lang=es) |

**Preguntas que quise responder**

| Proyecto | Pregunta | Hallazgo principal |
|---|---|---|
| [**6. Ingreso y sexo en Ecuador**](projects/06-ecuador-income-gap/README.es.md) (análisis propio) | ¿De dónde sale la brecha de ingresos entre mujeres y hombres? | La mujer promedio tiene 50 centavos por cada dólar del hombre promedio, sobre todo por el acceso al trabajo pagado |
| [**5. Propinas en taxis**](projects/05-taxi-tips/README.es.md) (análisis propio) | ¿Quién decide la propina, el pasajero o la pantalla? | El 64% de las propinas con tarjeta coincide al centavo con un botón, y un centavo de redondeo puede engañar a un modelo |

**Casos del certificado**

| Proyecto | Pregunta | Hallazgo principal |
|---|---|---|
| [**1. Retención de empleados**](projects/01-employee-retention/README.es.md) (proyecto final) | ¿Por qué se va la gente y quién sigue? | Tres reglas fáciles de leer encuentran al 92% de quienes se van, casi igual que un modelo complejo |
| [**2. Abandono en Waze**](projects/02-waze-churn/README.es.md) | ¿Se puede predecir qué usuarios se irán? | Contactar al 20% de los usuarios alcanza al 44% de los que abandonan, pero la mejor variable tiene un problema de tiempo |
| [**3. Afirmaciones en TikTok**](projects/03-tiktok-claims/README.es.md) | ¿Un video afirma algo o da una opinión? | Un modelo con 100% de exactitud que no se debe usar, y la prueba que lo demuestra |
| [**4. Tarifas de taxi en Nueva York**](projects/04-nyc-taxi-fares/README.es.md) | ¿Se puede cotizar antes del viaje? | Al quitar una fuga de información, el R² baja de 0,86 a 0,66. Un rango de precio honesto sí funciona |

El primer grupo se inspira en mi trabajo, pero usa solo datos públicos o simulados, nunca datos internos de una empresa.

## Habilidades

- **Estadística:** diseño y pesos de encuestas, descomposición, pruebas de hipótesis, intervalos bootstrap, análisis de supervivencia, tamaño de muestra para pruebas A/B
- **Pronósticos:** pruebas de estacionalidad, evaluación mes a mes, proyecciones con el avance del mes, presupuestos con reserva
- **Machine learning:** regresión logística, árboles, random forest, gradient boosting, clasificación de texto, regresión por cuantiles con calibración conforme
- **Criterio:** detección de fugas de información, revisión de datos imposibles, umbrales según costo, comparación con soluciones simples
- **Ingeniería:** paquete de Python reutilizable, pruebas unitarias, integración continua, notebooks reproducibles
- **Herramientas:** Python, pandas, scikit-learn, statsmodels, SciPy, matplotlib, Jupyter, pytest, Git, GitHub Actions, JavaScript

Cada carpeta tiene un **README** de una página para quien toma decisiones y un **notebook** con el análisis completo (en inglés). Las instrucciones para ejecutarlo están en la [versión en inglés](README.md#run-it).

## Sobre los datos

Los casos y los datos de los proyectos 1 a 5 vienen del certificado. Los de Waze y TikTok son sintéticos, Salifort Motors es una empresa ficticia y los viajes de taxi son una muestra de registros públicos de Nueva York. El proyecto 8 usa los registros de vehículos nuevos del SRI, el 9 los pagos del condado de Montgomery, Maryland, y el 10 datos simulados. El proyecto 7 usa Cell2Cell (Universidad de Duke) y el experimento de Orange Bélgica (Verhelst y otros, CC BY-NC-ND). El proyecto 6 usa los microdatos oficiales de la ENEMDU 2025 del INEC (CC BY 4.0). Las soluciones oficiales del curso **no** están incluidas aquí. Donde comparo con el enfoque del curso, el texto lo indica.
