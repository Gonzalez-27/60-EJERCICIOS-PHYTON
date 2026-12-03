
print("CALCULADORA DE INDICE DE MASA CORPORAL")

peso = float(input("Ingrese su peso KG: "))
estatura = float(input("Ingrese su estatura METROS: "))

# CALCULAR IMC

IMC = peso / (estatura ** 2)

# CLASIFICACION DE RESULTADO

if IMC < 18.5:
    print("BAJO DE PESO")

elif IMC >= 18.5 and IMC <= 24.9:
    print("PESO NORMAL")

elif IMC >= 25 and IMC <= 29.9:
    print("SOBREPESO")

else:
    print("OBESIDAD")

# MOSTRAR IMC (SIN ESPACIOS AL INICIO)
print("Su IMC es:", round(IMC, 2))





