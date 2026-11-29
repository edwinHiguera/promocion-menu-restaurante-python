"""
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante
Alumno: Edwin Enrique Higuera Gómez

Se aplica un 15 % de descuento a los productos que:
  1) pertenezcan a la categoría objetivo, y
  2) tengan un precio base mayor al umbral establecido.
"""

# ---------------------------------------------------------------
# Constantes de la promoción
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 20000
PORCENTAJE_DESCUENTO = 0.15  # 15 %

# ---------------------------------------------------------------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Sopa de lentejas", "Entradas", 12000],
    ["Churrasco", "Platos fuertes", 38000],
    ["Pollo a la plancha", "Platos fuertes", 18000],
    ["Limonada de coco", "Bebidas", 9000],
    ["Tres leches", "Postres", 14000],
    ["Jugo natural", "Bebidas", 7000],
]


# ---------------------------------------------------------------
# Módulo (función) que calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """Retorna el precio final de un producto.

    Aplica el descuento solo si la categoría es la objetivo
    y el precio base supera el umbral; de lo contrario,
    mantiene el precio base.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - PORCENTAJE_DESCUENTO)
    return precio_base


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    print("=" * 78)
    print(f"PROMOCIÓN: {PORCENTAJE_DESCUENTO * 100:.0f} % de descuento en "
          f"'{CATEGORIA_OBJETIVO}' con precio base mayor a ${UMBRAL_PRECIO:,}")
    print("=" * 78)
    print(f"{'Producto':<22}{'Categoría':<18}{'Precio base':>14}{'Precio final':>16}")
    print("-" * 78)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        # Marca para indicar si se aplicó la promoción
        marca = "  <- promoción" if precio_final < precio_base else ""

        print(f"{nombre:<22}{categoria:<18}"
              f"{'$' + format(precio_base, ',.0f'):>14}"
              f"{'$' + format(precio_final, ',.0f'):>16}{marca}")

    print("=" * 78)


if __name__ == "__main__":
    main()