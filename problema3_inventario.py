"""
Problema 3 - Control de inventario
Fundamentos de Programación - Fase 5 Evaluación Final POA

Descripción:
    Programa que recorre una matriz de inventario y calcula, para cada
    artículo, cuántas unidades se deben pedir para alcanzar el stock mínimo
    requerido. Al final imprime una lista de reabastecimiento.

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
    --------------------------------------------------
    Teclado mecánico          Cantidad a pedir: 6
    Mouse inalámbrico         Cantidad a pedir: 0
    Monitor 24 pulgadas       Cantidad a pedir: 5
    Cable HDMI                Cantidad a pedir: 0
    Disco SSD 512 GB          Cantidad a pedir: 5
    Audífonos                 Cantidad a pedir: 0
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
    """Imprime la lista de reabastecimiento a partir de la matriz de inventario.

    Recorre cada fila de la matriz, extrae el nombre, el stock actual y el
    stock mínimo, calcula la cantidad a pedir con `cantidad_a_pedir` y la
    muestra en pantalla en formato de tabla.

    Parámetros:
        matriz (list[list]): Lista de artículos con el formato
            [código, nombre, stock_actual, stock_minimo].

    Retorna:
        None. La función solo imprime resultados por consola.
    """
    # Encabezado del reporte
    print("LISTA DE REABASTECIMIENTO")
    print("-" * 50)

    for fila in matriz:
        # Extraer los campos necesarios de la fila (el código, índice 0, no se usa)
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Aplicar la regla de negocio
        pedido = cantidad_a_pedir(stock_actual, stock_minimo)

        # {nombre:<25} alinea el nombre a la izquierda en 25 caracteres
        print(f"{nombre:<25} Cantidad a pedir: {pedido}")


# Punto de entrada: se ejecuta solo cuando el archivo se corre directamente,
# no cuando se importa como módulo.
if __name__ == "__main__":
    mostrar_reabastecimiento(inventario)
