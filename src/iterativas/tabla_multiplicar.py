"""
Ejercicio 1: Tabla de multiplicar
Genera la tabla de multiplicar de un numero usando un bucle for
y la funcion range().
"""


def generar_tabla(numero: int, hasta: int = 10) -> list:
    """Retorna una lista de tuplas (multiplicador, resultado)."""
    tabla = []
    for i in range(1, hasta + 1):
        tabla.append((i, numero * i))
    return tabla


def main():
    try:
        numero = int(input("Ingresa un numero para ver su tabla: "))
    except ValueError:
        print("Error: ingresa un numero entero valido.")
        return

    print(f"\nTabla de multiplicar del {numero}:")
    for multiplicador, resultado in generar_tabla(numero):
        print(f"{numero} x {multiplicador} = {resultado}")


if __name__ == "__main__":
    main()
