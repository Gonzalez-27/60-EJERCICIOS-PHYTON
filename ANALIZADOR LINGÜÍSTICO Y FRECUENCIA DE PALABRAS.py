
import string

# 1. Ingresar el texto
palabra = input("Ingrese el texto: ")

# 2. Convertir a minúsculas
palabra = palabra.lower()

# 3. Eliminar signos de puntuación
palabra = palabra.translate(str.maketrans("", "", string.punctuation + "¡¿"))

# 4. Separar el texto en palabras
lista_palabras = palabra.split()

# 5. Contar la cantidad total de palabras
total = len(palabra)

# 6. Contar las palabras únicas
unicas = len(set(lista_palabras))

# 7. Construir el diccionario de frecuencias
frecuencias = {}

for p in lista_palabras:
    if p in frecuencias:
        frecuencias[p] += 1
    else:
        frecuencias[p] = 1

# 8. Identificar la palabra con mayor frecuencia
if frecuencias:
    mayor = max(frecuencias, key=frecuencias.get)
    cantidad = frecuencias[mayor]
else:
    mayor = "No hay palabras"
    cantidad = 0

# 9. Mostrar resultados
print("\nTexto limpio:", palabra)
print("Total de palabras:", total)
print("Palabras únicas:", unicas)
print("Diccionario de frecuencias:", frecuencias)
print("Palabra con mayor frecuencia:", mayor)
print("Cantidad de apariciones:", cantidad)

