# Fundamentos de Python: Control y Funciones

Proyecto de aprendizaje que integra y refuerza los conceptos básicos de
Python: **estructuras de control condicional**, **estructuras iterativas**
y **funciones**, mediante ejercicios prácticos organizados por tema.

##  Estructura del proyecto

```
fundamentos_python_control_fun/
└── src/
    ├── condicionales/
    │   ├── par_impar.py
    │   ├── mayor_de_edad.py
    │   ├── calculadora_simple.py
    │   └── clasificador_notas.py
    ├── iterativas/
    │   ├── tabla_multiplicar.py
    │   ├── suma_numeros.py
    │   ├── contador_vocales.py
    │   └── adivina_numero.py
    └── funciones/
        ├── funciones_basicas.py
        ├── calculadora_funciones.py
        ├── funciones_cadenas.py
        └── funciones_recursivas.py
```

##  Descripción de los ejercicios

### `condicionales/` — Estructuras de control condicional
| Archivo | Descripción |
|---|---|
| `par_impar.py` | Determina si un número es par o impar (`if`/`else`, `%`). |
| `mayor_de_edad.py` | Clasifica una persona por edad (`if`/`elif`/`else`). |
| `calculadora_simple.py` | Calculadora que elige la operación según el operador ingresado. |
| `clasificador_notas.py` | Convierte una nota numérica (0.0–5.0) en una letra de desempeño. |

### `iterativas/` — Estructuras iterativas
| Archivo | Descripción |
|---|---|
| `tabla_multiplicar.py` | Genera la tabla de multiplicar de un número (`for`, `range`). |
| `suma_numeros.py` | Suma números ingresados por el usuario hasta que digite 0 (`while`). |
| `contador_vocales.py` | Cuenta las vocales de una frase recorriéndola con `for`. |
| `adivina_numero.py` | Juego de adivinar un número con `while` y `break` implícito por condición. |

### `funciones/` — Funciones
| Archivo | Descripción |
|---|---|
| `funciones_basicas.py` | Funciones con parámetros, retorno y valores por defecto. |
| `calculadora_funciones.py` | Calculadora modular: cada operación es una función independiente. |
| `funciones_cadenas.py` | Funciones para invertir texto, contar palabras y detectar palíndromos. |
| `funciones_recursivas.py` | Factorial y Fibonacci implementados con recursividad. |

##  Cómo ejecutar cada ejercicio

**Requisitos:** tener instalado Python 3.x. Verifica la versión con:

```bash
python3 --version
```

Clona el repositorio y ubícate en la carpeta del proyecto:

```bash
git clone <URL-de-tu-repositorio>
cd fundamentos_python_control_fun
```

Ejecuta cualquier ejercicio individualmente indicando su ruta, por ejemplo:

```bash
python3 src/condicionales/par_impar.py
python3 src/iterativas/tabla_multiplicar.py
python3 src/funciones/funciones_recursivas.py
```

Cada script es interactivo: solicitará los datos necesarios por consola
(números, frases, edades, etc.) y mostrará el resultado en pantalla.

> 💡 En Windows, si `python3` no funciona, usa `python` en su lugar.

## 🗂️ Cómo versionar el proyecto con Git

```bash
git init
git add .
git commit -m "Proyecto inicial: ejercicios de condicionales, iterativas y funciones"
git branch -M main
git remote add origin <URL-de-tu-repositorio>
git push -u origin main
```

Se recomienda hacer un commit por cada bloque de ejercicios completado
(por ejemplo: "Agregar ejercicios de condicionales", "Agregar ejercicios
de estructuras iterativas", "Agregar ejercicios de funciones"), simulando
el avance por "niveles" del proyecto.

##  Objetivo de aprendizaje

Este proyecto permite demostrar el uso práctico de:
- Variables y literales.
- Operadores aritméticos y de comparación.
- Manejo básico de cadenas de texto.
- Estructuras condicionales (`if`, `elif`, `else`).
- Estructuras iterativas (`for`, `while`).
- Definición y uso de funciones (con parámetros, retorno, valores por
  defecto y recursividad).

##  Recursos de apoyo

- Documentación oficial de Python: https://docs.python.org/3/
