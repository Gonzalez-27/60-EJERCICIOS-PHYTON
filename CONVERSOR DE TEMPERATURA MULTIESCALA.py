temperatura = input("Ingrese la temperatura en °C: ")

#FORMULA
C = float(temperatura)

#Fahrenheit
F = (C * 9/5) + 32;
#Kelvin
K = C + 273.15;

#IMPRIMIR
print("Temperatura de Fahrenheit en Celsius: ",F)
print("Temperatura de Kelvin en Celsius: ",K)

if C <= -273.15:
        print("ADVERTENCIA LA TEMPERATURA INGRESADA ES INFERIOR AL CERO ABSOLUTO (-273.15 °C) ")