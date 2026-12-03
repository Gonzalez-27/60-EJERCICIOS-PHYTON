
print("SIMULADOR DE FACTURACION")

monto = float(input("Ingrese el monto de la compra: "))
cliente = input("Tipo de cliente (Regular, VIP o Corporativo): ").lower()
articulos = int(input("Cantidad de articulos: "))

descuento = 0

if monto < 0 or articulos < 0:
    print("Error: No se permiten valores negativos")

elif cliente == "vip":
    if monto > 500000:
        descuento = 0.15

elif cliente == "corporativo":
    descuento = 0.10
    if articulos > 20:
        descuento = 0.15

elif cliente == "regular":
    if monto > 300000:
        descuento = 0.05

else:
    print("Tipo de cliente incorrecto")

if monto >= 0 and articulos >= 0 and cliente in ["vip", "regular", "corporativo"]:

    valor_descuento = monto * descuento
    subtotal = monto - valor_descuento
    iva = subtotal * 0.19
    total = subtotal + iva

    print("\n----- FACTURA -----")
    print("Subtotal:", monto)
    print("Descuento:", valor_descuento)
    print("IVA:", iva)
    print("Total a pagar:", total)