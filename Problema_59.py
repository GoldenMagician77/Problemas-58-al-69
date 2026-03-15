# Problema 59: Crear la funcion que calcula la sumatoria

listanum = list(range(1,25))
def calcsum(lista):
    return sum(lista)
tot = calcsum(listanum)
print(f'listanum = {listanum}')
print(f'La sumatoria de la lista es {tot}')
