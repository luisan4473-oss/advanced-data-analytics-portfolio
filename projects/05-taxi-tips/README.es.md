# ¿Quién decide la propina: el pasajero o la pantalla?

**Análisis propio** · [Análisis completo, en inglés](notebook.ipynb) · [English](README.md)

## La respuesta corta

**El 64% de las propinas con tarjeta en los taxis de Nueva York es, al centavo, lo que cobraría un botón de 20, 25 o 30%.** La pantalla define la mayoría de las propinas, a cualquier hora y en cualquier tipo de viaje.

![Distribución de las propinas como parte de la cuenta](figures/tip_spikes.png)

## Cómo encontré los botones

Los datos no dicen quién presionó un botón. Pero las máquinas redondean, y cada empresa de pago lo hace a su manera: una al centavo más cercano y la otra hacia abajo, a múltiplos de 5 centavos. Eso deja una huella.

Como control, hice la misma prueba con porcentajes que no tienen botón. Coinciden solo el 0,3% de las veces.

![Centavos de diferencia frente a un 20% exacto](figures/rounding_fingerprint.png)

## Qué significa

- **El botón de "20%" es en realidad 22% de la tarifa**, porque también se aplica a impuestos, recargos y peajes.
- **Un centavo puede engañar a un modelo.** Si una propina "generosa" es de 20% o más, el redondeo convierte miles de propinas de 20% en 19,9%. Un modelo llega así a un AUC de 0,75. Con la etiqueta corregida baja a 0,53, casi una moneda al aire.

## Límites

Los botones se deducen de los montos exactos, no se observan. El análisis muestra cómo se usan estos botones, no qué pasaría con otros. Las propinas en efectivo no se registran.
