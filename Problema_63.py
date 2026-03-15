# Problema 63: Lista al cuadrado

def listacuad():
    print('Lista de cuadrados')
    listaog = []
    listacd = []
    try:
        cantidad = int(input('Ingrese la cantidad de numeros que se ingresaran: '))
        print(f'Ingrese {cantidad} numeros')
        for i in range(cantidad):
            valor = float(input(f'Ingrese el valor {i+1}: '))
            listaog.append(valor)
            cuad = valor ** 2
            listacd.append(cuad)
        print(f'La lista original es {listaog}')
        print(f'La lista elevada al cuadrado es {listacd}')
        return listaog, listacd
    except ValueError:
        print('Solo se permiten numeros')
        return None
listacuad()
