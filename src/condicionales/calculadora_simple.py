"""
Ejercicio 3: Calculadora simple con condicionales
Solicita dos numeros y un operador (+, -, *, /) y usa estructuras
condicionales para decidir que operacion aritmetica realizar.
"""


def calcular(num1: float, operador: str, num2: float):
    """Realiza la operacion aritmetica indicada por el operador."""
    if operador == "+":
        return num1 + num2
    elif operador == "-":
        return num1 - num2
    elif operador == "*":
        return num1 * num2
    elif operador == "/":
        if num2 == 0:
            return "Error: division por cero"
        return num1 / num2
    else:
        return "Error: operador no valido"


def main():
    try:
        num1 = float(input("Primer numero: "))
        operador = input("Operador (+, -, *, /): ").strip()
        num2 = float(input("Segundo numero: "))
    except ValueError:
        print("Error: ingresa numeros validos.")
        return

    resultado = calcular(num1, operador, num2)
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
