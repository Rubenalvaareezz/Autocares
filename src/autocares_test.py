from autocares import *

ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/Autocares/data/autocares.csv"


lectura = lee_autocares(ruta)
print(f"Se han registrado {len(lectura)} viajes registrados")
print(f"Los dos primeros registros son: ")
for e in lectura[:2]:
    print(e)

#Ejercicio 2
print(f"-----Ejercicio 2---------")
ejercicio2 = viaje_mas_kilometros(lectura, None)
print(ejercicio2)
ejercicio2 = viaje_mas_kilometros(lectura, {'IRIZAR', 'SETRA', 'MERCEDES-BENZ'})
print(ejercicio2)

#Ejercicio 3
print(f"-----Ejercicio 3---------")
ejercicio3 = autocar_mayor_beneficio(lectura)
print(f"El viaje con mayor beneficio es: {ejercicio3}")

#Ejercicio 4
print(f"-----Ejercicio 4---------")
ejercicio4 = promedio_viajeros_por_tipo(lectura, date(2024,2,10))
print(f"El promedio de viajeros por tipo es: {ejercicio4}")

ejerccicio5= meses_mas_viajeros_por_tipo(lectura,4)
print(ejerccicio5)
