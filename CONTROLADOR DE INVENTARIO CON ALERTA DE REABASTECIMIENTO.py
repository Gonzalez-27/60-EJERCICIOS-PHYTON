
# INVENTARIO DE PRODUCTOS

productos = {
    "Arroz": {"existencia": 5, "minimo": 10, "costo": 2000},
    "Azucar": {"existencia": 3, "minimo": 8, "costo": 3000},
    "Aceite": {"existencia": 2, "minimo": 10, "costo": 5000}
}

# REGISTRAR VENTA

nombre = input("Ingrese el producto a vender (Arroz, Azucar, Aceite): ")

if nombre in productos:

    venta = int(input("Ingrese las unidades que desea vender: "))

    if venta > 0 and venta <= productos[nombre]["existencia"]:

        productos[nombre]["existencia"] = productos[nombre]["existencia"] - venta

        print("Venta registrada correctamente")

    else:
        print("No hay suficientes unidades")

else:
    print("Producto no encontrado")


# REPORTE DE PRODUCTOS AGOTADOS

print("\nPRODUCTOS POR AGOTARSE")

for nombre, datos in productos.items():

    if datos["existencia"] < datos["minimo"]:

        print("Producto:", nombre)
        print("Existencia:", datos["existencia"])
        print("¡ALERTA! Producto casi agotado")


# CALCULAR REABASTECIMIENTO

total = 0

print("\nCOSTO DE REABASTECIMIENTO")

for nombre, datos in productos.items():

    if datos["existencia"] < datos["minimo"]:

        faltantes = datos["minimo"] - datos["existencia"]

        costo = faltantes * datos["costo"]

        total = total + costo

        print(nombre, "- Unidades por comprar:", faltantes)
        print("Costo:", costo)

print("TOTAL DE REABASTECIMIENTO:", total)



