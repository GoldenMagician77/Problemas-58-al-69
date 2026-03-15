# Problema 61: Funcion de perimetro


def perim():
    print('Calculadora de perimetro de un rectangulo')
    try:
        largo = float(input('Ingrese el largo del rectangulo: '))
        ancho = float(input('Ingrese el ancho del rectangulo: '))
        if largo <= 0 or ancho <= 0:
            print('Los valores del rectangulo no pueden ser menores o iguales a cero')
            return None
        perimetro = 2 * (largo + ancho)
        print(f'El perimetro del rectangulo es {perimetro}')
        return perimetro
    except ValueError:
        print('Solo se deben ingresar numeros')
        return None
perim()
