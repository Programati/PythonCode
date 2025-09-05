"Manejo de Funciones"

import os

os.system("cls")
# os.system("Python --version")


def sumar(*args: int) -> int:
    """Retorna la suma de todos los valores enteros."""
    resultado = 0
    for numero in args:
        resultado += numero

    return resultado


print(f"Resultado de la funcion SUMA: {sumar(1, 2, 3, 4, 5, 6, 7)}")


def multiplicar(*args: int) -> int:
    """Retorna la multiplicacion de todos los valores enteros"""
    resultado = 1
    for valor in args:
        resultado *= valor
    return resultado


print(f"Resultado de la funcion Multiplicar: {multiplicar(1, 2, 3, 4, 5)}")
print()


def tupla_nombres(*nombres: str):
    print("📝Lista de Nombres insertados:")
    for i, nombre in enumerate(nombres, start=1):
        print(i, nombre)


tupla_nombres("Julio", "Julian", "Juan", "Jacinto")
