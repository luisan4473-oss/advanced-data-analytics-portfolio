# Afirmaciones y opiniones en TikTok

[Análisis completo, en inglés](notebook.ipynb) · [English](README.md) · Clasificación de texto, auditoría de modelos

## La respuesta corta

El clasificador de texto llega a **100% de exactitud y no se debe usar**. Aprendió cómo empiezan las frases, no lo que dicen.

![Rendimiento usando solo la introducción o solo la afirmación](figures/framing_vs_statement.png)

## Cómo lo descubrí

Los textos siguen un patrón: *"alguien leyó en internet que* **la afirmación***"*. Separé la introducción de la afirmación y entrené un modelo con cada parte.

- Solo la introducción: ROC AUC de **1,00**, incluso con introducciones que el modelo nunca vio.
- Solo la afirmación: ROC AUC de **0,50**, igual que lanzar una moneda.
- 315 de las 322 afirmaciones aparecen **en los dos grupos**.

## Una regla de una línea es casi igual de buena

En estos datos, "10.000 vistas o más" detecta el 99,3% de las afirmaciones sin falsas alarmas. Solo funciona cuando el video ya se difundió, así que es una red de seguridad y no una prevención.

![Vistas por clase](figures/views_by_class.png)

## Recomendaciones

1. No usar el modelo de texto.
2. Usar la regla de vistas para priorizar videos que ya se difunden, después de comprobarla con datos reales.
3. Etiquetar textos reales y probar con temas y frases que el modelo nunca vio.

## Límites

Los textos y las cifras son sintéticos. Por eso mismo un resultado perfecto significa tan poco.
