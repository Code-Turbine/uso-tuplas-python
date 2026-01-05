#*********************************************************************
#Definicion y sintaxis de una tupla
#*********************************************************************

print('')
insectos = ("Mariposa", 'Escarabajo', "Libelula", 'Abeja')
empleado = ("Thomas", 'Müller', 40, 'Departamento de Informatica', 500.00)

print('Valores de la tupla con los nombres de insectos:', insectos)
print('Valores de la tupla con los datos de un empleado:', empleado)

#Definicion de una tupla de un solo elemento
edad = (40,) #Tupla de un solo element
producto = ('Computadora') #Elemento string con parentesis de agrupacion

print('Tupla de un solo elemento con una edad:', edad)
print('Dato string con parentesis de agrupacion:', producto)

#*********************************************************************
#Caracteristicas principales de una tupla
#*********************************************************************

#Inmutabilidad de una tupla
print('')
productos_informaticos = ('Tableta', 'Mouse', 'Teclado', 'Webcam')

try:
    productos_informaticos[0] = 'Pantalla'
except Exception:
    print('Una tupla es inmutable por lo que no se pueden alterar sus elementos')

#Ordenamiento de una tupla
print('')
for indice_producto, producto_informatico in enumerate(productos_informaticos):
    print('Accediendo al elemento ' + str(indice_producto) + ':', producto_informatico)

#Duplicacion de elemento de una tupla
print('')
colores = ('Amarillo', 'Verde Claro', 'Azul', 'Verde Claro', 'Azul', 'Amarillo')

print('Tupla con valores duplicados:', colores)

#Heterogeneidad de una tupla
#Esta la mostramos en la tupla "empleado" que definimos inicialmente en el codigo

#*********************************************************************
#Operaciones comunes de una tupla
#*********************************************************************

#Idexado y slicing o rebanado de una tupla
print('')
marcas_computadoras = ('DELL', 'Alienware', 'HP', 'Lenovo')

print('Accediendo al primer elemento de la tupla:', marcas_computadoras[0]) #DELL
print('Accediendo al segundo elemento de la tupla:', marcas_computadoras[1]) #Alienware
print('Accediendo al tercer elemento de la tupla:', marcas_computadoras[2]) #HP
print('Accediendo al cuarto elemento de la tupla:', marcas_computadoras[3]) #Lenovo

print('Accediendo al cuarto y ultimo elemento de la tupla con indices negativos:', marcas_computadoras[-1]) #Lenovo
print('Accediendo al tercer elemento de la tupla con indices negativos:', marcas_computadoras[-2]) #HP
print('Accediendo al segundo elemento de la tupla con indices negativos:', marcas_computadoras[-3]) #Alienware
print('Accediendo al primer elemento de la tupla con indices negativos:', marcas_computadoras[-4]) #DELL

print('Accediendo a un intervalo de elementos', marcas_computadoras[1:3]) #('Alienware', 'HP')

#Desempaquetado de una tupla
print('')
ciudadano = ('Helene', 'Fisher', 45, 'Femenino')
nombre, apellido, edad, genero = ciudadano
print('Nombre del ciudadano:', nombre) #Helene
print('Apellido del ciudadano:', apellido) #Fisher
print('Edad del ciudadano:', edad) #45
print('Genero del ciudadano:', genero) #Femenino

#Metodos integrados de una tupla
print('')
instrumentos_musicales = ('Violin', 'Cello', 'Clarinete', 'Cello', 'Oboe', 'Clarinete', 'Cello')

print('Cuantas veces aparece el elemento "Clarinete" en la tupla "Intrumentos Musicales":', instrumentos_musicales.count('Clarinete')) #2
print('Cuantas veces aparece el elemento "Cello" en la tupla "Intrumentos Musicales":', instrumentos_musicales.count('Cello')) #3
print('Indice de la primera aparicion del elemento "Oboe" en la tupla "Instrumentos Musicales":', instrumentos_musicales.index('Oboe')) #4

#*********************************************************************
#Cuando usar tuplas en lugar de listas?
#*********************************************************************

#Usando tuplas como claves de un diccionario
print('')
ubicaciones = {(52.52437, 13.41053): "Berlin",(35.6895, 139.69171): "Tokio"}
print('Accediendo al valor "Berlin":',ubicaciones[(52.52437, 13.41053)]) #Berlin
print('Accediendo al valor "Tokio":',ubicaciones[(35.6895, 139.69171)]) #Tokio

#Usando tuplas para retornar multiples valores
print('')
def obtener_latitud_longitud():
    return (52.52437, 13.41053)  # Devuelve una tupla con la latitud y longitud de la ciudad de "Berlin"

print('Latitud y longitud de la ciudad de "Berlin":', obtener_latitud_longitud()) #(52.52437, 13.41053)

#*********************************************************************
#Inmutabilidad relativa de una tupla
#*********************************************************************

print('')
numeros_enteros = (26,12,[77,33])
print('Valores originales de la tupla "Numeros Enteros":', numeros_enteros)
numeros_enteros[2][0] = 26
print('Tupla "Numeros Enteros" con los valores modificados de la lista:', numeros_enteros)