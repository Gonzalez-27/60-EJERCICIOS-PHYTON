import math

# Lista para guardar las temperaturas
temperaturas = []

# Ingresar 15 temperaturas
for i in range(15):
    valor = float(input("Ingrese la temperatura: "))
    temperaturas.append(valor)

# Calcular el promedio
suma = 0

for temperatura in temperaturas:
    suma += temperatura

promedio = suma / 15

# Calcular la desviacion estandar
suma_cuadrados = 0

for temperatura in temperaturas:
    suma_cuadrados += (temperatura - promedio) ** 2

desviacion = math.sqrt(suma_cuadrados / 15)

# Buscar temperaturas anomalas
anomalas = []

for i in range(15):
    if abs(temperaturas[i] - promedio) > 2.5 * desviacion:
        anomalas.append(i + 1)

# Mostrar resultados
print("\n--- RESULTADOS ---")
print("Promedio:", promedio)
print("Desviacion estandar:", desviacion)

if desviacion == 0:
    print("Todas las temperaturas son iguales.")

elif len(anomalas) > 0:
    print("Lecturas anomalas:", anomalas)

else:
    print("No se encontraron anomalias.")
