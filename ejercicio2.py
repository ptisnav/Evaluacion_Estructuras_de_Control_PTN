#Pablo Tíscar Navarrete
#Enunciado:Una tienda en línea cobra 4,95 € de gastos de envío, salvo en dos casos en los que el envío es gratis: si el cliente es premium o si la compra es de 50 € o más. Escribe un programa que pida el importe de la compra y si el cliente es premium (S/N, en mayúscula o minúscula), y muestre los gastos de envío y el total a pagar.
try:
    importe=float(input("Ingrese el importe a pagar en euros: "))
    premium=input("¿Es usted cliente premium? (S/N): ")
    envio=4.95
    if premium.upper()=="S" or premium.upper()=="N" and importe>0:
        if premium.upper()=="S" or importe>=50:
            print("El importe total de la compra son",importe,"€ y no se le cobran gastos de envío")
        else:
            importe=importe+envio
            print("El importe total de la compra son",importe,"€ incluyendo los gastos de envío que son", envio,"€")
    else:
        raise ValueError
except ValueError:
    print("Los valores introducidos no son válidos")
