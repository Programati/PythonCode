"Manejo de Bucle en Python"
import os
#os.system("clear")


#Bucle WHILE
"""
NUM_MAX = 1
print('Bienvenido al sistema!!!\n')
rta = input('Desea ingresar al menú?\n[S|N]: ')
contador = 0
while rta == 'S' or rta == 's':
    print('Hola mundo!')
    contador +=1
    rta = input('Desea otro saludo?\n[S|N]: ')
    if contador == NUM_MAX:
        print('Su número máximo de saludos ah llegado al límite, vuelva mañana!')
        break
else:
    print('Usted no quiere más saludos!\n')
print('Sistema cerrado!!!')
"""


#Bucle FOR
""" nombre = input('Ingrese su nombre:\n')
for persona in nombre:
    print(persona) """

for tabla in range(1,3):
    for multiplo in range(1,11):
        resultado = tabla * multiplo
        print(f'{tabla} * {multiplo} = {resultado}')
    print('-----------------------')
print('FIN')

#contador = 0
#while contador < 10:
#    contador +=1
#    if contador % 2 == 0:
#        continue
#    print(contador)


""" while True:
    try:
        num = int(input("Ingrese un número: "))
        if num < 0:
            print("El número debe ser mayor a 0")
        else:
            print(f"Ah ingrsado el número {num}")
            break
    except:
        print("Sólo debe ingresar números!")
print("Sistema finalizado")
 """

for num in range(2,10,3):
    print(num, end = "-")
os.system("clear")
#Mostrar tablas de multiplicar
#Pasarle el número de la tabla y mostrarlos
def tablas_para_mostrar(*args):
    for tabla in args:
        print(f"Tabla del {tabla}")
        for n in range(1,11):
            resultado = tabla * n
            print(f"{tabla} x {n} = {resultado}")
        print("------------")

tablas_para_mostrar(1,3,4,50)

animales = ["perro", "gato", "raton", "loro", "pez", "canario"]
animales_mayus = [animal.upper() for animal in animales if animal == "gato"]
print(animales_mayus)
