"""
main.py
Menu principal para ejecutar cualquier ejercicio del proyecto sin tener
que recordar la ruta de cada script. Cada "nivel" agrupa los ejercicios
de un tema (condicionales, iterativas, funciones).
"""

import runpy
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

EJERCICIOS = {
    "1": ("Condicionales: Par o impar", "condicionales/par_impar.py"),
    "2": ("Condicionales: Mayor de edad", "condicionales/mayor_de_edad.py"),
    "3": ("Condicionales: Calculadora simple", "condicionales/calculadora_simple.py"),
    "4": ("Condicionales: Clasificador de notas", "condicionales/clasificador_notas.py"),
    "5": ("Iterativas: Tabla de multiplicar", "iterativas/tabla_multiplicar.py"),
    "6": ("Iterativas: Suma de numeros", "iterativas/suma_numeros.py"),
    "7": ("Iterativas: Contador de vocales", "iterativas/contador_vocales.py"),
    "8": ("Iterativas: Adivina el numero", "iterativas/adivina_numero.py"),
    "9": ("Funciones: Funciones basicas", "funciones/funciones_basicas.py"),
    "10": ("Funciones: Calculadora con funciones", "funciones/calculadora_funciones.py"),
    "11": ("Funciones: Funciones con cadenas", "funciones/funciones_cadenas.py"),
    "12": ("Funciones: Funciones recursivas", "funciones/funciones_recursivas.py"),
}


def mostrar_menu():
    print("\n=== Fundamentos de Python: Control y Funciones ===")
    for clave, (nombre, _) in EJERCICIOS.items():
        print(f"{clave}. {nombre}")
    print("0. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("\nElige un ejercicio para ejecutar: ").strip()

        if opcion == "0":
            print("Hasta luego!")
            break

        if opcion not in EJERCICIOS:
            print("Opcion invalida, intenta de nuevo.")
            continue

        _, ruta_relativa = EJERCICIOS[opcion]
        ruta_completa = os.path.join(BASE_DIR, ruta_relativa)
        print(f"\n--- Ejecutando: {ruta_relativa} ---\n")
        runpy.run_path(ruta_completa, run_name="__main__")


if __name__ == "__main__":
    main()
