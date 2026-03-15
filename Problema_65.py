# Problema 65: Factorial y total

def Factos():
    print('Calcular los factoriales')
    num = []
    factor = []
    try:
        cant = int(input('Introduce el numero de factoriales a calcular: '))
        print(f'Ingresa {cant} numeros enteros positivos')
        for i in range(cant):
            numero = int(input(f'Valor {i+1}: '))
            if numero < 0:
                print('Solo se permiten numeros positivos')
                return
            fact = calcfac(numero)
            num.append(numero)
            factor.append(fact)
        print('Numero/s [] Factorial/es')
        for n, f in zip (num, factor):
            print(f'{n:6} [] {f:12}')
        print(f'La cantidad de numeros totales leidos es de {len(num + factor)}')
        return num, factor
    except ValueError:
        print('Solo se permiten numeros enteros')
        return None, None
def calcfac(n):
    if n == 0 or n == 1:
        return 1
    resul = 1
    for i in range(2, n + 1):
        resul *= i
    return resul
Factos()
