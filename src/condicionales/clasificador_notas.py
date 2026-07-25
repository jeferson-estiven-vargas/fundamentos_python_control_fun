"""
Ejercicio 4: Clasificador de notas academicas
Convierte una nota numerica (0 a 5) en una letra de desempeno,
usando comparaciones anidadas (if / elif / else).
"""


def clasificar_nota(nota: float) -> str:
    """Devuelve la letra de desempeno segun la nota (escala 0.0 a 5.0)."""
    if nota < 0 or nota > 5:
        return "Nota fuera de rango"
    elif nota >= 4.5:
        return "A - Excelente"
    elif nota >= 4.0:
        return "B - Sobresaliente"
    elif nota >= 3.0:
        return "C - Aceptable"
    else:
        return "D - Insuficiente"


def main():
    try:
        nota = float(input("Ingresa la nota (0.0 a 5.0): "))
    except ValueError:
        print("Error: ingresa un numero valido.")
        return

    print(f"Resultado: {clasificar_nota(nota)}")


if __name__ == "__main__":
    main()
