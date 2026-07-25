"""
Ejercicio 2: Calculadora modular con funciones
Cada operacion aritmetica se implementa como una funcion independiente,
mostrando el principio de reutilizacion de codigo mediante funciones.
"""


def sumar(a: float, b: float) -> float:
    return a + b


def restar(a: float, b: float) -> float:
    return a - b


def multiplicar(a: float, b: float) -> float:
    return a * b


def dividir(a: float, b: float):
    """Retorna a/b o un mensaje de error si b es 0."""
    if b == 0:
        return "Error: division por cero"
    return a / b


OPERACIONES = {
    "1": ("Suma", sumar),
    "2": ("Resta", restar),
    "3": ("Multiplicacion", multiplicar),
    "4": ("Division", dividir),
}


def main():
    print("Calculadora con funciones")
    for clave, (nombre, _) in OPERACIONES.items():
        print(f"{clave}. {nombre}")

    opcion = input("Elige una operacion (1-4): ").strip()
    if opcion not in OPERACIONES:
        print("Opcion invalida.")
        return

    try:
        a = float(input("Primer numero: "))
        b = float(input("Segundo numero: "))
    except ValueError:
        print("Error: ingresa numeros validos.")
        return

    nombre, funcion = OPERACIONES[opcion]
    resultado = funcion(a, b)
    print(f"{nombre} -> Resultado: {resultado}")


if __name__ == "__main__":
    main()
