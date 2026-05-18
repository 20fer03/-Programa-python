def determinar_cantidad_a_pedir(actual,minimo):
    return minimo - actual if actual < minimo else 0

def ejecutar_auditoria():
    inventario = [
        ["A001", "Laptop", 10, 15],
        ["A002", "Mouse", 30, 20],
        ["A003", "Teclado", 12, 16],
        ["A004", "Monitor", 8, 4],
        ["A005", "Impresora", 4, 8]
    ]

    for _, nombre, actual, minimo in inventario:
        cantidad_a_pedir = determinar_cantidad_a_pedir(actual, minimo)
        print(f"Articulo: {nombre}, Cantidad a pedir: {cantidad_a_pedir}")
if __name__ == "__main__":    ejecutar_auditoria()
