"""
Ejercicio 1: Par o impar
Determina si un numero ingresado por el usuario es par o impar
usando estructuras condicionales (if/else) y el operador modulo (%).
"""


def es_par(numero: int) -> bool:
    """Retorna True si el numero es par, False si es impar."""
    return numero % 2 == 0


def main():
    entrada = input("Ingresa un numero entero: ")
    try:
        numero = int(entrada)
    except ValueError:
        print("Error: debes ingresar un numero entero valido.")
        return

    if es_par(numero):
        print(f"El numero {numero} es PAR.")
    else:
        print(f"El numero {numero} es IMPAR.")


if __name__ == "__main__":
    main()
