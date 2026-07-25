"""
Ejercicio 3: Funciones para manejo de cadenas
Incluye funciones para invertir texto, contar palabras y verificar
si una palabra es un palindromo.
"""


def invertir_cadena(texto: str) -> str:
    """Retorna el texto invertido."""
    return texto[::-1]


def contar_palabras(texto: str) -> int:
    """Cuenta la cantidad de palabras en un texto."""
    return len(texto.split())


def es_palindromo(palabra: str) -> bool:
    """Verifica si una palabra se lee igual al derecho y al reves."""
    limpio = palabra.lower().replace(" ", "")
    return limpio == limpio[::-1]


def main():
    texto = input("Ingresa una frase: ")

    print(f"Texto invertido: {invertir_cadena(texto)}")
    print(f"Cantidad de palabras: {contar_palabras(texto)}")

    palabra = input("\nIngresa una palabra para verificar si es palindromo: ")
    if es_palindromo(palabra):
        print(f"'{palabra}' SI es un palindromo.")
    else:
        print(f"'{palabra}' NO es un palindromo.")


if __name__ == "__main__":
    main()
