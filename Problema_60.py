# Problema 60: Crear la funcion promedio usando la funcion sumatoria

listnum = list(range(1,25))
def sumprom(lista):
    suma = sum(lista)
    cant = len(lista)
    prom = suma/cant
    return prom
prom = sumprom(listnum)
print(f'listnum = {listnum}')
print(f'El promedio es {prom}')
