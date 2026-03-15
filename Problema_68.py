# Problema 68: Numeros primos

def Primo():
    try:
        numero = int(input('Numero: '))
        if esprim(numero):
            print(f'El numero {numero} es primo')
        else:
            print(f'El numero {numero} no es primo')
    except ValueError:
        print('Error')

def esprim(numero):
    if numero < 2:
        return False
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            return False
    return True

Primo()
