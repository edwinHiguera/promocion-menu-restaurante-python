# Promoción en el menú de un restaurante

Programa en Python que gestiona el menú de un restaurante mediante una matriz y aplica un descuento del 15 % a los productos que cumplen una regla de promoción.

## Regla de la promoción

Un producto recibe el descuento solo si cumple **ambas** condiciones:

1. Pertenece a la categoría objetivo (por defecto, `"Platos fuertes"`).
2. Su precio base es **mayor** que el umbral (por defecto, `20000`).

Si no cumple alguna, mantiene su precio base. La comparación es estricta: un precio igual al umbral no recibe descuento.

## Uso

Requiere Python 3 y no necesita librerías externas.

```bash
python Fase_5_problema_2_Edwin_Higuera.py
```

## Ejemplo de salida

```text
==============================================================================
PROMOCIÓN: 15 % de descuento en 'Platos fuertes' con precio base mayor a $20,000
==============================================================================
Producto              Categoría            Precio base    Precio final
------------------------------------------------------------------------------
Bandeja paisa         Platos fuertes           $32,000         $27,200  <- promoción
Sopa de lentejas      Entradas                 $12,000         $12,000
Churrasco             Platos fuertes           $38,000         $32,300  <- promoción
Pollo a la plancha    Platos fuertes           $18,000         $18,000
Limonada de coco      Bebidas                   $9,000          $9,000
Tres leches           Postres                  $14,000         $14,000
Jugo natural          Bebidas                   $7,000          $7,000
==============================================================================
```

## Cómo funciona

El menú es una matriz donde cada fila tiene el formato `[nombre, categoría, precio_base]`:

```python
menu = [
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Sopa de lentejas", "Entradas", 12000],
    # ...
]
```

La función `calcular_precio_final` contiene la regla de negocio. Solo calcula y retorna el valor, no imprime nada:

```python
def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - PORCENTAJE_DESCUENTO)
    return precio_base
```

La función `main` recorre la matriz con un ciclo `for`, llama a la función para cada producto y muestra el nombre, el precio base y el precio final.

Conceptos aplicados: matrices, constantes, estructura selectiva con condición compuesta (`and`), estructura repetitiva y funciones.

## Configuración

La promoción se cambia editando las constantes al inicio de `Fase_5_problema_2_Edwin_Higuera.py`, sin tocar la lógica:

| Constante | Descripción | Valor por defecto |
|-----------|-------------|-------------------|
| `CATEGORIA_OBJETIVO` | Categoría a la que aplica el descuento | `"Platos fuertes"` |
| `UMBRAL_PRECIO` | Precio mínimo (exclusivo) para recibir descuento | `20000` |
| `PORCENTAJE_DESCUENTO` | Fracción del descuento | `0.15` |

Para agregar productos, añade filas a la matriz `menu` con el formato `["Nombre", "Categoría", precio]`.
