# Retención de empleados en Salifort Motors

**Proyecto final del certificado** · [Análisis completo, en inglés](notebook.ipynb) · [English](README.md)

## La respuesta corta

La gente se va por tres razones distintas, y **tres reglas simples encuentran al 92%**. Recursos Humanos no necesita un modelo difícil de explicar para actuar.

![Rotación por grupo de riesgo](figures/risk_segments.png)

| Grupo | Quiénes son | Parte de quienes se van | Acción sugerida |
|---|---|---|---|
| **Desconectados** | 2 proyectos, pocas horas, baja satisfacción | 42% | Revisar el rol y la carga en los primeros tres años |
| **Agotados** | Satisfacción muy baja, casi siempre 6 o 7 proyectos | 26% | Limitar a cinco proyectos |
| **Alto desempeño** | 5 años o más, mejores evaluaciones, muchas horas | 24% | Conversar sobre su carrera antes del quinto año |

## Qué hace distinto a este análisis

- **Los duplicados inflaban los resultados.** Una de cada cinco filas es una copia exacta. Si se quedan, el modelo ya vio el 29% de los datos de prueba.
- **Los promedios esconden la historia.** La rotación es alta en los dos extremos de carga, así que la regresión logística encuentra solo al 18% de quienes se van.
- **Lo simple se comparó con lo complejo**, con datos que ninguno había visto:

| | Encuentra | Acierta |
|---|---|---|
| Gradient boosting | 93% | 98% |
| Tres reglas fáciles de leer | 92% | 95% |

## Límites

Son datos públicos de práctica, con patrones más limpios que los reales. Las acciones deberían empezar como un piloto con un grupo de comparación. Un puntaje de riesgo sirve para abrir una conversación, nunca para decidir en contra de alguien.
