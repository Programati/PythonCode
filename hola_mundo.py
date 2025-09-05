"Ejecutando Python"
import os
os.system("clear")
""" valor_a = input('Ingrese un número:\n')
if isinstance(valor_a, int):
    a = valor_a
    print('Ah ingresado el valor', a)
else:
    print('Error!. Sólo se permite números')
valor_b = input('Ingrese una sola palabra:\n')
print(valor_b * 3) """
cadena_sucia = '\n\t\t  \tCadena Limpia\n\t \t\t'
#limpiar todo
print(cadena_sucia.strip())
print('\n')
#limpiar solo del lado izquierdo
print(cadena_sucia.lstrip())
print('\n')
#limpiar solo del lado derecho
print(cadena_sucia.rstrip())
a: bool = True
a = 2
#El editor me va a avisar que esto es un error, pero el lenguaje en tiempo de ejecución, va a cambiar al tipo asignado al último
#Es decir, como Python es de tipado devil, no tendrá problemas al cambiar de tipo en plena ejecución
#SOLO SIRVE para modo de advertencia a los programadores
print(a)
nombre = ""
if nombre:
    print("Nombre tiene algo")

edad = 17
mensaje = "Eres mayor de edad" if edad >= 18 else "Eres menor de edad"
print(mensaje)
