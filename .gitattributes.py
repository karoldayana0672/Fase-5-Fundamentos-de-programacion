# Auto detect text files and perform LF normalization

def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a solicitar para reabastecer un artículo.
    Si stock_actual < stock_minimo, retorna (stock_minimo - stock_actual).
    Si stock_actual >= stock_minimo, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def validar_entero_no_negativo(mensaje: str) -> int:
    """
    Solicita un número entero mayor o igual a 0 por consola y maneja errores
    si el usuario ingresa texto o valores negativos.
    """
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("Error: el valor no puede ser negativo. Intenta de nuevo.")
                continue
            return valor
        except ValueError:
            print("Error: debes ingresar un número entero válido.")


def agregar_articulos_manual(inventario: list[list]) -> None:
    """
    Permite agregar nuevos artículos a la matriz de inventario validando entradas.
    Formato de fila: [codigo, nombre, stock_actual, stock_minimo]
    """
    cantidad_nuevos = validar_entero_no_negativo(
        "\n¿Cuántos artículos deseas agregar manualmente? (0 para omitir): "
    )

    for i in range(1, cantidad_nuevos + 1):
        print(f"\n--- Registro del artículo #{i} ---")
        codigo = input("Código del artículo: ").strip() or f"ART-{len(inventario) + 1:02d}"
        nombre = input("Nombre del artículo: ").strip()
        while not nombre:
            print("Error: el nombre del artículo no puede estar vacío.")
            nombre = input("Nombre del artículo: ").strip()

        stock_actual = validar_entero_no_negativo("Stock actual: ")
        stock_minimo = validar_entero_no_negativo("Stock mínimo requerido: ")

        inventario.append([codigo, nombre, stock_actual, stock_minimo])


def mostrar_reporte_reabastecimiento(inventario: list[list]) -> None:
    """
    Recorre la matriz de inventario, valida cada fila y muestra el nombre del
    artículo junto con la cantidad exacta a solicitar.
    """
    if not inventario:
        print("\nEl inventario está vacío. No hay artículos para evaluar.")
        return

    print("\n" + "=" * 58)
    print("           REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 58)
    print(f"{'ARTÍCULO':<28} | {'PEDIR':>6} | {'ESTADO'}")
    print("-" * 58)

    total_unidades_pedir = 0

    for indice, fila in enumerate(inventario, start=1):
        try:
            _, nombre, stock_actual, stock_minimo = fila
            stock_actual = int(stock_actual)
            stock_minimo = int(stock_minimo)

            if stock_actual < 0 or stock_minimo < 0:
                raise ValueError("Valores negativos en el inventario.")

            pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
            total_unidades_pedir += pedir
            estado = "Reabastecer" if pedir > 0 else "OK"

            print(f"{nombre:<28} | {pedir:>6} | {estado}")

        except (ValueError, TypeError) as error:
            print(f"[Fila {indice}] Datos inválidos omitidos ({error})")

    print("-" * 58)
    print(f"Total de unidades a solicitar: {total_unidades_pedir}")
    print("=" * 58)


def main() -> None:
    # Matriz base con 6 artículos (cumple el mínimo de 5)
    # Formato: [Código, Nombre, Stock actual, Stock mínimo requerido]
    matriz_inventario = [
        ["ART-01", "Teclado mecánico", 4, 10],
        ["ART-02", "Mouse inalámbrico", 18, 10],
        ["ART-03", "Monitor 24 pulgadas", 5, 5],
        ["ART-04", "Cable HDMI 2.0", 2, 12],
        ["ART-05", "Disco SSD 1TB", 7, 10],
        ["ART-06", "Webcam Full HD", 14, 8],
    ]

    print("=== SISTEMA DE CONTROL DE INVENTARIO (FASE 5) ===")
    opcion = input("¿Deseas agregar artículos por teclado? (s/n): ").strip().lower()
    if opcion == "s":
        agregar_articulos_manual(matriz_inventario)

    mostrar_reporte_reabastecimiento(matriz_inventario)


if __name__ == "__main__":
    main()
