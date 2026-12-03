
print("BIENVENIDO AL VALIDADOR DE TARJETA")

tarjeta = input("Ingrese su numero de tarjeta\n"
                "16 DIGITOS: ")

if len(tarjeta) == 16 and tarjeta.isdigit():

    suma = 0

    for i in range(14, -1, -1):
        print(i)

        # MULTIPLICAR
        if (14 - i) % 2 == 0:
            resultado = int(tarjeta[i]) * 2

            # RESTAR -9
            if resultado > 9:
                resultado = resultado - 9

            # SUMAR
            suma = suma + resultado

        else:
            suma = suma + int(tarjeta[i])

    # SUMAR EL ULTIMO DIGITO
    suma = suma + int(tarjeta[15])

    # MOSTRAR SUMA TOTAL
    print("SUMA TOTAL:", suma)

    # VALIDAR
    if suma % 10 == 0:
        print("TARJETA VALIDA")
    else:
        print("TARJETA NO VALIDA")

else:
    print("DEBE INGRESAR 16 DIGITOS NUMERICOS")

