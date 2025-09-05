"Diccionario de datos"
alumnos = {
    35682 : 'Matias',
    36682: 'Jose',
    37682: 'Martinez'
}
print(alumnos.get(36682))
#print(alumnos.keys())
#print(alumnos.values())
for lu, nombre in alumnos.items():
    print(f'LU: {lu}, Alumno: {nombre}')
