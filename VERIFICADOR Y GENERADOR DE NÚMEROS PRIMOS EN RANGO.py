
# VERIFICADOR Y GENERADOR DE NUMEROS PRIMOS EN RANGO

# SOLICITAR RANGO
inicio = int(input("INGRESE EL NUMERO INICIAL: "))
fin = int(input("INGRESE EL NUMERO FINAL: "))

# VALIDAR RANGO
if inicio <= 0 or fin <= 0:
    print("LOS NUMEROS DEBEN SER ENTEROS POSITIVOS")

elif inicio > fin:
    print("EL RANGO NO ES VALIDO")

else:
    total_primos = 0

    print("\nLOS NUMEROS PRIMOS EN EL RANGO SON:")

    # RECORRER EL RANGO
    for numero in range(inicio, fin + 1):

        primo = True

        # VERIFICAR SI ES PRIMO
        if numero > 1:
            for divisor in range(2, numero):
                if numero % divisor == 0:
                    primo = False
                    break

            if primo:
                print(numero)
                total_primos += 1

    # MOSTRAR TOTAL
    print("\nTOTAL DE NUMEROS PRIMOS ENCONTRADOS:", total_primos)
