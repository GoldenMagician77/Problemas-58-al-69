# Problema 58: Crear una funcion para llenar una lista de numeros

def crear_listanum():
    listanum = list(range(2, 21))
    return listanum
listanum = crear_listanum()
print('listanum =', listanum)
print(f'Contiene {len(listanum)} numeros')
