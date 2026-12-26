# Portafolio de Análisis Avanzado de Datos

**Luis** · Certificado Google Advanced Data Analytics · [English version](README.md)

Diez proyectos y un juego. La mayoría parte de los casos y datos del certificado. Todos hacen la pregunta que viene después de un buen resultado: **¿podemos confiar en él y qué hacemos con él?**

| Proyecto | Pregunta | Hallazgo principal |
|---|---|---|
| [**1. Retención de empleados**](projects/01-employee-retention) (proyecto final) | ¿Por qué se va la gente y quién sigue? | Tres reglas fáciles de leer encuentran al 92% de quienes se van, casi igual que un modelo complejo |
| [**2. Abandono en Waze**](projects/02-waze-churn) | ¿Se puede predecir qué usuarios se irán? | Contactar al 20% de los usuarios alcanza al 44% de los que abandonan, pero la mejor variable tiene un problema de tiempo |
| [**3. Afirmaciones en TikTok**](projects/03-tiktok-claims) | ¿Un video afirma algo o da una opinión? | Un modelo con 100% de exactitud que no se debe usar, y la prueba que lo demuestra |
| [**4. Tarifas de taxi en Nueva York**](projects/04-nyc-taxi-fares) | ¿Se puede cotizar antes del viaje? | Al quitar una fuga de información, el R² baja de 0.86 a 0.66. Un rango de precio honesto sí funciona |
| [**5. Propinas en taxis**](projects/05-taxi-tips) (análisis propio) | ¿Quién decide la propina, el pasajero o la pantalla? | El 64% de las propinas con tarjeta coincide al centavo con un botón, y un centavo de redondeo puede engañar a un modelo |
| [**6. Ingreso y sexo en Ecuador**](projects/06-ecuador-income-gap/README.es.md) (análisis propio) | ¿De dónde sale la brecha de ingresos entre mujeres y hombres? | La mujer promedio tiene 50 centavos por cada dólar del hombre promedio, sobre todo por el acceso al trabajo pagado |
| [**7. Ofertas de retención en telefonía**](projects/07-telecom-offers/README.es.md) (análisis propio) | ¿A quién darle una oferta y cuándo? | La lista de riesgo llega tarde: el churn salta de 15% a 45% en dos meses, y un experimento real muestra lo difícil que es probar que una oferta funciona |
| [**8. Temporadas de compra de autos en Ecuador**](projects/08-vehicle-seasons/README.es.md) (análisis propio) | ¿Cuándo ofrecer financiamiento vehicular? | De cinco temporadas populares, solo se sostiene el fin de año. Los últimos tres días de cada mes traen el 28% de las compras |
| [**9. Pagos a proveedores**](projects/09-supplier-payments/README.es.md) (análisis propio) | ¿Cuánto dinero hará falta el próximo mes? | La temporada, la historia y las facturas abiertas bajan el error de 24% a 14% |
| [**10. Proyección de campañas**](projects/10-campaign-projection/README.es.md) (datos simulados) | El día 10, ¿cómo va a cerrar el mes? | Proyectar cada campaña encuentra el 83% de los problemas el día 10. [Prueba el tablero](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/?lang=es) |

## Juega: ¿lo lanzarías?

[![Primer caso del juego](docs/preview.jpg)](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/?lang=es)

[**Abrir el juego**](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/?lang=es). Cinco propuestas de lanzamiento basadas en estos proyectos. Revisa la evidencia, prueba los modelos reales en tu navegador y decide con una probabilidad. Al final te evalúa como a un modelo: según qué tan calibrado está tu criterio.

## Una mirada

![Horas y satisfacción de quienes se quedaron y se fueron](projects/01-employee-retention/figures/three_groups_of_leavers.png)

## Habilidades

- **Estadística:** diseño y pesos de encuestas, descomposición, pruebas de hipótesis, intervalos bootstrap, análisis de supervivencia, tamaño de muestra para pruebas A/B
- **Machine learning:** regresión logística, árboles, random forest, gradient boosting, clasificación de texto, regresión por cuantiles con calibración conforme
- **Criterio:** detección de fugas de información, revisión de datos imposibles, umbrales según costo, comparación con soluciones simples
- **Ingeniería:** paquete de Python reutilizable, pruebas unitarias, integración continua, notebooks reproducibles

Cada carpeta tiene un **README** de una página para quien toma decisiones y un **notebook** con el análisis completo (en inglés). Las instrucciones para ejecutarlo están en la [versión en inglés](README.md#run-it).

## Sobre los datos

Los casos y los datos de los proyectos 1 a 5 vienen del certificado. Los de Waze y TikTok son sintéticos, Salifort Motors es una empresa ficticia y los viajes de taxi son una muestra de registros públicos de Nueva York. El proyecto 8 usa los registros de vehículos nuevos del SRI, el 9 los pagos del condado de Montgomery, Maryland, y el 10 datos simulados. El proyecto 7 usa Cell2Cell (Universidad de Duke) y el experimento de Orange Bélgica (Verhelst y otros, CC BY-NC-ND). El proyecto 6 usa los microdatos oficiales de la ENEMDU 2025 del INEC (CC BY 4.0). Las soluciones oficiales del curso **no** están incluidas aquí. Donde comparo con el enfoque del curso, el texto lo indica.
