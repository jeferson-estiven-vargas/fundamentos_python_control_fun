"""
Ejercicio 3: Contador de vocales
Recorre una cadena de texto caracter por caracter usando un for
y cuenta cuantas vocales contiene.
"""


def contar_vocales(texto: str) -> dict:
    """Retorna un diccionario con el conteo de cada vocal en el texto."""
    vocales = "aeiou"
    conteo = {v: 0 for v in vocales}

    for caracter in texto.lower():
        if caracter in vocales:
            conteo[caracter] += 1

    return conteo


def main():
    texto = input("Ingresa una frase: ")
    resultado = contar_vocales(texto)

    print("\nConteo de vocales:")
    for vocal, cantidad in resultado.items():
        print(f"'{vocal}': {cantidad}")

    total = sum(resultado.values())
    print(f"Total de vocales: {total}")


if __name__ == "__main__":
    main()
