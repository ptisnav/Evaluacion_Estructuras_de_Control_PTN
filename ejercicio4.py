#Pablo Tíscar Navarrete
#Enunciado:Escribe un programa que simule un cajero automático. Primero pide el saldo inicial (no puede ser negativo) y después muestra este menú hasta que se elija salir:
saldo=float(input("Ingrese el saldo total de su cuenta: "))
contador=0
while True:
    print("1. Ingresar  2. Retirar  3. Consultar saldo  4. Salir")
    opcion = input("Opción: ")

    if opcion == "1":
        print("Has elegido ingresar")
        contador=contador+1
        ingreso=float(input("Ingresa el valor del ingreso: "))
        if ingreso>0:
            saldo=saldo+ingreso
            print("El valor actual de su cuenta es de ",round(saldo,2),"€")
        else:
            print("El ingreso introducido no es válido")
            continue

    elif opcion == "2":
        print("Has elegido retirar saldo")
        contador = contador + 1
        retirada=float(input("Ingresa el valor de la retirada: "))
        if retirada%10==0 and retirada<=saldo:
            saldo=saldo-retirada
            print("El saldo actual de su cuenta son", saldo, "€")
            bcincuenta=retirada//50
            resto=retirada%50
            bveinte=resto//20
            resto2=resto%20
            bdiez=resto2//10
            print("Retiras",bcincuenta,"billetes de cincuenta",bveinte,"billetes de veinte",bdiez,"billetes de diez")
        else:
            print("La retirada introducida no es válida")
            continue

    elif opcion == "3":
        print("Has elegido consultar tu saldo")
        print("Tu saldo es de", saldo, "€")
        print("Hoy has realizado", contador,"operaciones")

    elif opcion == "4":
        print("Has elegido salir. ¡Hasta pronto!")
        break

    else:
        print("Opción no válida")