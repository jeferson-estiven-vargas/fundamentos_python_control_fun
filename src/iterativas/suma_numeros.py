"""
Ejercicio 2: Suma acumulada con while
Solicita numeros al usuario hasta que ingrese 0 y va acumulando
la suma total, demostrando el uso de la estructura while.
"""


def sumar_hasta_cero() -> float:
    """Solicita numeros al usuario y los suma hasta que se ingrese 0."""
    total = 0
    numero = None

    while numero != 0:
        entrada = input("Ingresa un numero (0 para terminar): ")
        try:
            numero = float(entrada)
        except ValueError:
            print("Entrada invalida, intenta de nuevo.")
            continue

        total += numero

    return total


def main():
    total = sumar_hasta_cero()
    print(f"\nLa suma total es: {total}")


if __name__ == "__main__":
    main()
