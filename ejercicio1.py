#Pablo Tíscar Navarrete
#Enunciado: Escribe un programa que pida los kilómetros recorridos, los litros consumidos y el precio del litro de combustible, y muestre, con dos decimales:
try:
    kilometros = float(input("Ingrese el número de kilometros recorridos: "))
    litros = float(input("Ingrese el total de litros consumidos: "))
    precio= float(input("Ingrese el precio por litro de combustible: "))
    if kilometros <= 0 and litros <= 0 and precio <= 0:
        raise ValueError
    else:
        consumo=(litros/kilometros)*100
        coste=litros*precio
        print("Ha habido un consumo de",round(consumo,2) ,"litros por cada cien kilometros y el coste total del viaje serán ", round(coste,2),"€.")
except ValueError:
    print("Los datos introducidos no son válidos.")