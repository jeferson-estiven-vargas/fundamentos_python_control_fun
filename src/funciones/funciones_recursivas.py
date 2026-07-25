"""
Ejercicio 4: Funciones recursivas
Implementa el factorial y la secuencia de Fibonacci usando recursividad,
un concepto avanzado dentro del tema de funciones.
"""


def factorial(n: int) -> int:
    """Calcula el factorial de n de forma recursiva."""
    if n < 0:
        raise ValueError("El factorial no esta definido para numeros negativos")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """Calcula el n-esimo termino de la secuencia de Fibonacci (recursivo)."""
    if n < 0:
        raise ValueError("n debe ser mayor o igual a 0")
    if n in (0, 1):
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def main():
    try:
        numero = int(input("Ingresa un numero para calcular su factorial: "))
        print(f"{numero}! = {factorial(numero)}")
    except ValueError as error:
        print(f"Error: {error}")

    try:
        cantidad = int(input("\n¿Cuantos terminos de Fibonacci quieres ver?: "))
        secuencia = [fibonacci(i) for i in range(cantidad)]
        print(f"Secuencia de Fibonacci: {secuencia}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
