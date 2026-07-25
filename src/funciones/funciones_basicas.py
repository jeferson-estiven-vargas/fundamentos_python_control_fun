"""
Ejercicio 1: Funciones basicas
Ejemplos de definicion de funciones simples: con y sin parametros,
con valor de retorno y con valores por defecto.
"""


def saludar(nombre: str = "Aprendiz") -> str:
    """Retorna un saludo personalizado. Usa un valor por defecto."""
    return f"Hola, {nombre}! Bienvenido al curso de Python."


def sumar(a: float, b: float) -> float:
    """Retorna la suma de dos numeros."""
    return a + b


def es_par(numero: int) -> bool:
    """Retorna True si el numero es par."""
    return numero % 2 == 0


def main():
    print(saludar())
    print(saludar("Camila"))
    print(f"3 + 5 = {sumar(3, 5)}")
    print(f"¿10 es par? {es_par(10)}")
    print(f"¿7 es par? {es_par(7)}")


if __name__ == "__main__":
    main()
