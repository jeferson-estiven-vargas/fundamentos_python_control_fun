"""
Ejercicio 2: Clasificacion por edad
Usa if / elif / else para clasificar a una persona segun su edad:
menor de edad, adulto joven o adulto mayor.
"""


def clasificar_edad(edad: int) -> str:
    """Devuelve la categoria correspondiente a la edad dada."""
    if edad < 0:
        return "Edad invalida"
    elif edad < 18:
        return "Menor de edad"
    elif edad < 60:
        return "Adulto"
    else:
        return "Adulto mayor"


def main():
    try:
        edad = int(input("Ingresa tu edad: "))
    except ValueError:
        print("Error: ingresa un numero entero valido.")
        return

    categoria = clasificar_edad(edad)
    print(f"Categoria: {categoria}")


if __name__ == "__main__":
    main()
