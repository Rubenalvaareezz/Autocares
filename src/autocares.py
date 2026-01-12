from collections import defaultdict

import csv
from typing import NamedTuple
from datetime import date, datetime
Viaje = NamedTuple("Viaje",
            [("inicio", datetime), #fecha y hora de inicio del viaje.
            ("fin", datetime), #fecha y hora de fin del viaje.
            ("kms", float), #kilometros recorridos.
            ("num_viajeros", int)]) #número de viajeros.
Autocar = NamedTuple("Autocar",
            [("matricula", str), #matrícula del autocar.
            ("marca", str), #marca del autocar.
            ("plazas", int), #número de plazas para viajeros.
            ("tipo", str), #tipo del autocar.
            ("precio",int), #precio que cuesta alquilarlo diariamente.
            ("viajes", list[Viaje])]) #Lista con los viajes realizados.
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
             "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

#Ejercicio 1
def lee_autocares(ruta:str)->list[Autocar]:
    with open(ruta, encoding="utf-8") as f:
        lector = csv.reader(f, delimiter = ",")
        next(lector)
        res = []
        for matricula, marca, plazas, tipo,precio, viajes in lector:
            plazas = int(plazas)
            precio = int(precio)
            viajes = parsea_viajes(viajes)
            tupla = Autocar(matricula, marca, plazas, tipo, precio, viajes)
            res.append(tupla)
    return res
            
def parsea_viajes(viajes:str) -> list[Viaje]:
    
    if not viajes or viajes.strip() == "":
        return []
    viajes = viajes.strip("[]")
    lista_viajes = []
    trozos_viajes = viajes.strip().split("*")
    for trozo in trozos_viajes:
        datos = trozo.strip().split(";")
        if len(datos) == 4:
            inicio, fin, kms, num_viajeros = datos
            inicio = datetime.strptime(inicio, "%d/%m/%Y %H:%M")
            fin = datetime.strptime(fin, "%d/%m/%Y %H:%M")
            kms = float(kms)
            num_viajeros = int(num_viajeros)
            viaje_obj = Viaje(inicio, fin, kms, num_viajeros)
            lista_viajes.append(viaje_obj)
    return lista_viajes

def viaje_mas_kilometros(autocares:list[Autocar], marcas:set[str]|None=None)-> tuple[str,
Viaje]:
    res = []
    for e in autocares:
        if marcas == None or e.marca in marcas:
            for i in e.viajes:
                res.append((e.matricula,i))
    if not res:
        return None
    return max(res, key= lambda t:t[1].kms)

def autocar_mayor_beneficio(autocar:list[Autocar])-> tuple[str,str,float]:
    res = []
    for e in autocar:
        beneficio = 0.0
        for i in e.viajes:
            dias = (i.fin.date()-i.inicio.date()).days+1
            if i.kms > 0:
                beneficio += (e.precio*dias)/i.kms
                res.append((e.matricula,e.marca,beneficio))
    return max(res, key=lambda t:t[2])
        
#Ejercicio 4
def promedio_viajeros_por_tipo(autocares: list[Autocar], fecha:date|None=None)->dict[str,float]:
        dicc = defaultdict(list)
        todos_los_tipos = {e.tipo for e in autocares}
        for e in autocares: 
            for viaje in e.viajes:
                if fecha == None or viaje.inicio.date() <= fecha<=viaje.fin.date():
                    dicc[e.tipo].append(viaje.num_viajeros)
        res ={}
        for tipo,viajeros in dicc.items():
            promedio = sum(viajeros)/len(viajeros)
            if len(viajeros)  > 1:
                res[tipo] = promedio
            else:
                res[tipo] = None 
        return res
                    
                    
#Ejercicio 5
def meses_mas_viajeros_por_tipo(autocares:list[Autocar],n:int)->dict[str,list[tuple[int,int]]]:
    dicc = defaultdict(lambda: defaultdict(int))
    for e in autocares:
        for i in e.viajes:
            mes = i.inicio.month
            dicc[e.tipo][mes]+=(i.num_viajeros)
    res = {}
    for tipo, meses_info in dicc.items():
        lista_meses = list(meses_info.items())
        lista_ordenada = sorted(lista_meses, key=lambda t: t[1], reverse=True)
        res[tipo] = lista_ordenada[:n]
    return res
   
        