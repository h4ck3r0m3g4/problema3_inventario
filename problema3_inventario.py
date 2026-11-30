"""
Problema 3 - Control de inventario
Fundamentos de Programación - Fase 5 Evaluación Final POA

Descripción:
    Programa que recorre una matriz de inventario y calcula, para cada
    artículo, cuántas unidades se deben pedir para alcanzar el stock mínimo
    requerido. Al final imprime una lista de reabastecimiento y un resumen.

Estructura de datos:
    La matriz `inventario` es una lista de listas. Cada fila representa un
    artículo con el siguiente formato:

        índice 0 -> Código del artículo      (str)
        índice 1 -> Nombre del artículo      (str)
        índice 2 -> Stock actual             (int)
        índice 3 -> Stock mínimo requerido   (int)

Regla de negocio:
    - Si stock actual < stock mínimo  ->  pedir (stock mínimo - stock actual)
    - Si stock actual >= stock mínimo ->  pedir 0

Salida esperada:
    LISTA DE REABASTECIMIENTO
    -------------------------------------------------------
    A001   Teclado mecánico          Cantidad a pedir: 6
    A002   Mouse inalámbrico         Cantidad a pedir: 0
    A003   Monitor 24 pulgadas       Cantidad a pedir: 5
    A004   Cable HDMI                Cantidad a pedir: 0
    A005   Disco SSD 512 GB          Cantidad a pedir: 5
    A006   Audífonos                 Cantidad a pedir: 0
    -------------------------------------------------------
    Artículos que requieren pedido: 3
    Total de unidades a pedir: 16
"""

# ---------------------------------------------------------------------------
# Datos de entrada: matriz de inventario
# [Código, Nombre, Stock actual, Stock mínimo requerido]
# ---------------------------------------------------------------------------
inventario = [
    ["A001", "Teclado mecánico", 4, 10],      # Bajo el mínimo -> pedir 6
    ["A002", "Mouse inalámbrico", 15, 10],    # Sobre el mínimo -> pedir 0
    ["A003", "Monitor 24 pulgadas", 0, 5],    # Agotado -> pedir 5
    ["A004", "Cable HDMI", 12, 12],           # Igual al mínimo -> pedir 0
    ["A005", "Disco SSD 512 GB", 3, 8],       # Bajo el mínimo -> pedir 5
    ["A006", "Audífonos", 20, 6],             # Sobre el mínimo -> pedir 0
]


def cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad exacta a pedir para un artículo.

    Parámetros:
        stock_actual (int): Unidades disponibles actualmente en bodega.
        stock_minimo (int): Unidades mínimas que se deben tener.

    Retorna:
        int: Unidades faltantes para llegar al mínimo, o 0 si el stock
        actual ya cumple (es mayor o igual al mínimo).

    Ejemplos:
        >>> cantidad_a_pedir(4, 10)
        6
        >>> cantidad_a_pedir(12, 12)
        0
        >>> cantidad_a_pedir(20, 6)
        0
    """
    # Solo se pide cuando hay déficit; nunca se devuelve un valor negativo.
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(matriz):
    """Imprime la lista de reabastecimiento y un resumen final.

    Recorre cada fila de la matriz, calcula la cantidad a pedir con
    `cantidad_a_pedir`, la muestra junto al código y nombre del artículo,
    y acumula los totales para el resumen.

    Parámetros:
        matriz (list[list]): Lista de artículos con el formato
            [código, nombre, stock_actual, stock_minimo].

    Retorna:
        None. La función solo imprime resultados por consola.
    """
    total_unidades = 0          # Acumulador: suma de todas las unidades a pedir
    articulos_con_pedido = 0    # Contador: artículos con pedido mayor a 0

    # Encabezado del reporte
    print("LISTA DE REABASTECIMIENTO")
    print("-" * 55)

    # Desempaquetado: cada fila se separa directamente en sus 4 campos
    for codigo, nombre, stock_actual, stock_minimo in matriz:
        pedido = cantidad_a_pedir(stock_actual, stock_minimo)

        # Actualizar acumuladores
        total_unidades += pedido
        if pedido > 0:
            articulos_con_pedido += 1

        # :<6 y :<25 alinean el texto a la izquierda en 6 y 25 caracteres
        print(f"{codigo:<6} {nombre:<25} Cantidad a pedir: {pedido}")

    # Resumen final
    print("-" * 55)
    print(f"Artículos que requieren pedido: {articulos_con_pedido}")
    print(f"Total de unidades a pedir: {total_unidades}")


# Punto de entrada: se ejecuta solo cuando el archivo se corre directamente,
# no cuando se importa como módulo.
if __name__ == "__main__":
    mostrar_reabastecimiento(inventario)
