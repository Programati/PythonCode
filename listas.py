"Listas en Python"
ciudades = ['Formosa', 'Bs As', 'Cordoba', 'Chaco', 'Correintes']
for ciudad in ciudades:
    print(ciudad)
lenguaje = 'Python'
letras = list(lenguaje)
print(letras)
print(lenguaje)
#Con los negativos, recorrecmos la lista hacia a tras
ciudades.insert(1,'Misiones')
print(len(ciudades))
frutas = ['Manzana', 'Naranja']
carne = ['Milanesa', 'Pollo', 'pollo']
compras = frutas + carne
print('Lista de compras: ', compras)
print('Pollo' in carne)
url = 'www.matidev.io/Home/Novedades'
nueva_url = url.split('/',2)
print(nueva_url[0]+'/Contacto/'+nueva_url[2])
lista_desordenada = ['Mandarina', 'Ananá', 'Lavandina', 'Coca-Cola', 'Harina', 'Limon']
lista_desordenada1 = lista_desordenada
lista_desordenada.append('Zapallo')
lista_ordenada = sorted(lista_desordenada)
lista_ordenada1 = lista_ordenada
print(lista_ordenada)
print(lista_ordenada1)

#SLICE o trocear listas
lista1 = [1,2,3,4]
lista2 = [[1,2],["ITEM",4]]
lista3 = [1,2,3,4,5,6,7,8]
print(lista1[2:])
print(lista2[1][0])
print(lista3[1::2])
