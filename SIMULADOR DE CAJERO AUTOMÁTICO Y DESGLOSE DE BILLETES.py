
# DINERO
monto = int(input("INGRESE LA CANTIDAD DE DINERO A RETIRAR: "))

saldo_disponible = 1000000

if monto <= 0:
    print("MONTO NO VALIDO")

elif monto > saldo_disponible:
    print("MONTO NO DISPONIBLE")

elif monto % 10000 != 0:
    print("EL MONTO DEBE SER MULTIPLO DE $10.000")

else:
    print("EL MONTO A RETIRAR ES:", monto)

    billetes = [100000, 50000, 20000, 10000]

    total_billetes = 0
    dinero = monto

    print("EL DESGLOSE EXACTO DE BILLETES ENTREGADOS ES:")

    for billete in billetes:
        cantidad = dinero // billete

        if cantidad > 0:
            print(cantidad, "billete(s) de $", billete)
            total_billetes += cantidad

        dinero = dinero % billete

    print("TOTAL DE BILLETES ENTREGADOS:", total_billetes)

   



