"""
Ejercicio 4: Adivina el numero
Juego simple que usa while con break para repetir el ciclo hasta
que el usuario adivine el numero secreto, dando pistas en cada intento.
"""

import random


def jugar(numero_secreto: int, intentos_maximos: int = 5) -> bool:
    """Ejecuta el juego de adivinanza. Retorna True si el jugador gana."""
    intentos = 0

    while intentos < intentos_maximos:
        entrada = input(f"Intento {intentos + 1}/{intentos_maximos} - Adivina el numero (1-100): ")
        try:
            intento = int(entrada)
        except ValueError:
            print("Ingresa un numero entero valido.")
            continue

        intentos += 1

        if intento == numero_secreto:
            print(f"¡Correcto! El numero era {numero_secreto}.")
            return True
        elif intento < numero_secreto:
            print("El numero secreto es MAYOR.")
        else:
            print("El numero secreto es MENOR.")

    print(f"Se acabaron los intentos. El numero era {numero_secreto}.")
    return False


def main():
    numero_secreto = random.randint(1, 100)
    jugar(numero_secreto)


if __name__ == "__main__":
    main()
